
from django.conf import settings
from django.db import models


class ImageDetection(models.Model):

    LABEL_CHOICES = [
        ("ai", "AI Generated"),
        ("hum", "Human Created"),
        ("error", "Analysis Error"),
    ]

    REVIEW_CHOICES = [
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
        ("needs_review", "Needs Further Review"),
    ]

    image = models.ImageField(upload_to="ai_detection/")

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="image_detections",
    )

    label = models.CharField(
        max_length=10,
        choices=LABEL_CHOICES,
        blank=True,
    )

    confidence_score = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_image_detections",
    )

    is_reviewed = models.BooleanField(default=False)

    human_decision = models.CharField(
        max_length=20,
        choices=REVIEW_CHOICES,
        blank=True,
    )

    reviewed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Detection #{self.pk} - {self.label or 'Pending'}"
