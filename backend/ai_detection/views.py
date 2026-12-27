
from django.utils import timezone
from PIL import Image, UnidentifiedImageError

from rest_framework.views import APIView
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status

from .models import ImageDetection
from .detector import detect_image
from .serializers import (
    ImageDetectionUploadSerializer,
    ImageDetectionReviewSerializer,
)


class ImageDetectionView(GenericAPIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    serializer_class = ImageDetectionUploadSerializer

    def post(self, request):
        if request.user.role not in ["student", "warden"]:
            return Response(
                {"error": "You are not allowed to upload evidence."},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        uploaded_image = serializer.validated_data["image"]

        try:
            with Image.open(uploaded_image) as image:
                image.verify()

            uploaded_image.seek(0)

            with Image.open(uploaded_image) as image:
                rgb_image = image.convert("RGB")
                try:
                    result = detect_image(rgb_image)
                finally:
                    rgb_image.close()

        except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
            return Response(
                {"error": "Invalid or unsupported image file."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except Exception:
            return Response(
                {"error": "Image analysis is temporarily unavailable."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        detection = ImageDetection.objects.create(
            image=uploaded_image,
            uploaded_by=request.user,
            label=result["label"],
            confidence_score=result["score"],
        )

        return Response(
            {
                "message": "Image analyzed successfully.",
                "detection_id": detection.id,
                "label": detection.label,
                "confidence_score": detection.confidence_score,
                "review_status": "Pending human review",
            },
            status=status.HTTP_201_CREATED,
        )



class WardenDetectionReviewView(GenericAPIView):
    queryset = ImageDetection.objects.none()
    permission_classes = [IsAuthenticated]
    serializer_class = ImageDetectionReviewSerializer

    def get(self, request, detection_id=None):
        if request.user.role != "warden":
            return Response(
                {"error": "Only wardens can view detection reviews."},
                status=status.HTTP_403_FORBIDDEN,
            )

        if detection_id is not None:
            try:
                item = ImageDetection.objects.select_related(
                    "uploaded_by", "reviewed_by"
                ).get(pk=detection_id)
            except ImageDetection.DoesNotExist:
                return Response(
                    {"error": "Detection not found."},
                    status=status.HTTP_404_NOT_FOUND,
                )

            return Response({
                "id": item.id,
                "image": request.build_absolute_uri(item.image.url),
                "uploaded_by": item.uploaded_by.username,
                "ai_label": item.label,
                "confidence_score": item.confidence_score,
                "is_reviewed": item.is_reviewed,
                "human_decision": item.human_decision,
                "reviewed_by": (
                    item.reviewed_by.username if item.reviewed_by else None
                ),
                "reviewed_at": item.reviewed_at,
            })

        detections = ImageDetection.objects.filter(
            is_reviewed=False
        ).select_related("uploaded_by")

        data = [
            {
                "id": item.id,
                "image": request.build_absolute_uri(item.image.url),
                "uploaded_by": item.uploaded_by.username,
                "ai_label": item.label,
                "confidence_score": item.confidence_score,
                "created_at": item.created_at,
            }
            for item in detections
        ]

        return Response(data)

    def post(self, request, detection_id):
        if request.user.role != "warden":
            return Response(
                {"error": "Only wardens can review detections."},
                status=status.HTTP_403_FORBIDDEN,
            )

        try:
            detection = ImageDetection.objects.get(pk=detection_id)
        except ImageDetection.DoesNotExist:
            return Response(
                {"error": "Detection not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        if detection.is_reviewed:
            return Response(
                {"error": "This detection has already been reviewed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        detection.human_decision = serializer.validated_data["human_decision"]
        detection.reviewed_by = request.user
        detection.reviewed_at = timezone.now()
        detection.is_reviewed = True

        detection.save(
            update_fields=[
                "human_decision",
                "reviewed_by",
                "reviewed_at",
                "is_reviewed",
            ]
        )

        return Response(
            {
                "message": "Detection reviewed successfully.",
                "detection": ImageDetectionReviewSerializer(detection).data,
            },
            status=status.HTTP_200_OK,
        )
