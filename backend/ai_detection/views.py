from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from PIL import Image, UnidentifiedImageError

from .models import ImageDetection
from .detector import detect_image


class ImageDetectionView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        uploaded_image = request.FILES.get("image")

        if not uploaded_image:
            return Response(
                {"error": "Please upload an image."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            with Image.open(uploaded_image) as image:
                image.verify()

            uploaded_image.seek(0)

            with Image.open(uploaded_image) as image:
                result = detect_image(image.convert("RGB"))

        except (UnidentifiedImageError, OSError):
            return Response(
                {"error": "Invalid image file."},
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