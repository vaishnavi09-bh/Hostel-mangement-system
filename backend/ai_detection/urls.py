
from django.urls import path
from .views import ImageDetectionView, WardenDetectionReviewView

urlpatterns = [
    path("analyze/", ImageDetectionView.as_view(), name="image-detection"),
    path(
        "reviews/",
        WardenDetectionReviewView.as_view(),
        name="warden-detection-reviews",
    ),
    path(
        "reviews/<int:detection_id>/",
        WardenDetectionReviewView.as_view(),
        name="warden-detection-review",
    ),
]
