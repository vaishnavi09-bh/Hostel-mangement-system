from rest_framework import serializers


class ImageDetectionUploadSerializer(serializers.Serializer):
    image = serializers.ImageField()
