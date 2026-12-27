from django.contrib import admin
from .models import ImageDetection


@admin.register(ImageDetection)
class ImageDetectionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "uploaded_by",
        "label",
        "confidence_score",
        "is_reviewed",
        "created_at",
    )

    list_filter = ("label", "is_reviewed", "created_at")
    search_fields = ("uploaded_by__username",)
    readonly_fields = ("created_at",)