from django.urls import path
from .views import ImageDetectionView

urlpatterns = [
    path("analyze/", ImageDetectionView.as_view(), name="image-detection"),
]