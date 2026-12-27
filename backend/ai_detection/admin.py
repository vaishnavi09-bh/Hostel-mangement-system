
from django.contrib import admin
from .models import ImageDetection


@admin.register(ImageDetection)
class ImageDetectionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "uploaded_by",
        "label",
        "confidence_score",
        "human_decision",
        "is_reviewed",
        "reviewed_by",
        "reviewed_at",
        "created_at",
    )

    list_filter = (
        "label",
        "human_decision",
        "is_reviewed",
        "created_at",
    )

    search_fields = (
        "uploaded_by__username",
        "reviewed_by__username",
    )

    readonly_fields = (
        "created_at",
        "reviewed_at",
        "label",
        "confidence_score",
        "uploaded_by",
        "image",
    )

    ordering = ("-created_at",)
