
from io import BytesIO
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from PIL import Image

from .models import ImageDetection

User = get_user_model()


def create_test_image():
    buffer = BytesIO()
    Image.new("RGB", (100, 100), color="blue").save(buffer, format="JPEG")
    return SimpleUploadedFile(
        "test.jpg",
        buffer.getvalue(),
        content_type="image/jpeg",
    )


class ImageDetectionAPITests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="student_test",
            password="testpassword123",
            role="student",
        )
        self.client.force_login(self.user)

    @patch("ai_detection.views.detect_image")
    def test_valid_image_upload(self, mock_detect):
        mock_detect.return_value = {
            "label": "ai",
            "score": 0.95,
        }

        response = self.client.post(
            "/ai-detection/analyze/",
            {"image": create_test_image()},
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["label"], "ai")
        self.assertEqual(ImageDetection.objects.count(), 1)

    def test_invalid_image_upload(self):
        invalid_file = SimpleUploadedFile(
            "invalid.jpg",
            b"not an image",
            content_type="image/jpeg",
        )

        response = self.client.post(
            "/ai-detection/analyze/",
            {"image": invalid_file},
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(ImageDetection.objects.count(), 0)

    def test_upload_without_image(self):
        response = self.client.post("/ai-detection/analyze/", {})

        self.assertEqual(response.status_code, 400)

    def test_unauthenticated_upload(self):
        self.client.logout()

        response = self.client.post(
            "/ai-detection/analyze/",
            {"image": create_test_image()},
        )

        self.assertEqual(response.status_code, 403)

    def test_principal_cannot_upload(self):
        principal = User.objects.create_user(
            username="principal_test",
            password="testpassword123",
            role="principal",
        )
        self.client.force_login(principal)

        response = self.client.post(
            "/ai-detection/analyze/",
            {"image": create_test_image()},
        )

        self.assertEqual(response.status_code, 403)
