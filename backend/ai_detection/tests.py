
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

    
    def create_detection(self):
        return ImageDetection.objects.create(
            image=create_test_image(),
            uploaded_by=self.user,
            label="ai",
            confidence_score=0.95,
        )

    def test_student_cannot_view_reviews(self):
        response = self.client.get("/ai-detection/reviews/")
        self.assertEqual(response.status_code, 403)

    def test_warden_can_view_pending_reviews(self):
        warden = User.objects.create_user(
            username="warden_test",
            password="testpassword123",
            role="warden",
        )
        self.client.force_login(warden)
        self.create_detection()

        response = self.client.get("/ai-detection/reviews/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_warden_can_review_detection(self):
        warden = User.objects.create_user(
            username="warden_test",
            password="testpassword123",
            role="warden",
        )
        self.client.force_login(warden)
        detection = self.create_detection()

        response = self.client.post(
            f"/ai-detection/reviews/{detection.id}/",
            {"human_decision": "accepted"},
        )

        self.assertEqual(response.status_code, 200)

        detection.refresh_from_db()
        self.assertTrue(detection.is_reviewed)
        self.assertEqual(detection.human_decision, "accepted")
        self.assertEqual(detection.reviewed_by, warden)
        self.assertIsNotNone(detection.reviewed_at)

    def test_student_cannot_review_detection(self):
        detection = self.create_detection()

        response = self.client.post(
            f"/ai-detection/reviews/{detection.id}/",
            {"human_decision": "accepted"},
        )

        self.assertEqual(response.status_code, 403)

