
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from PIL import Image, UnidentifiedImageError

from .models import ImageDetection
from .detector import detect_image
from .serializers import ImageDetectionUploadSerializer


class ImageDetectionView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        # Only students and wardens can submit evidence.
        if request.user.role not in ["student", "warden"]:
            return Response(
                {"error": "You are not allowed to upload evidence."},
                status=status.HTTP_403_FORBIDDEN,
            )

        # Validate uploaded image using the serializer.
        serializer = ImageDetectionUploadSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        uploaded_image = serializer.validated_data["image"]

        # Verify image and run AI detection.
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

        # Save prediction for human review.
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
