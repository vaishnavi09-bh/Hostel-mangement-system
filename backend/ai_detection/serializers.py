
from rest_framework import serializers
from .models import ImageDetection


class ImageDetectionUploadSerializer(serializers.Serializer):
    image = serializers.ImageField()


class ImageDetectionReviewSerializer(serializers.ModelSerializer):
    reviewed_by_username = serializers.CharField(
        source="reviewed_by.username",
        read_only=True,
    )

    class Meta:
        model = ImageDetection
        fields = [
            "id",
            "label",
            "confidence_score",
            "is_reviewed",
            "human_decision",
            "reviewed_by_username",
            "reviewed_at",
        ]
        read_only_fields = [
            "id",
            "label",
            "confidence_score",
            "is_reviewed",
            "reviewed_by_username",
            "reviewed_at",
        ]
