import os
from functools import lru_cache

from django.conf import settings
from transformers import pipeline


@lru_cache(maxsize=1)
def load_detector():
    model_name = getattr(
        settings,
        "AI_DETECTOR_MODEL",
        "Ateeqq/ai-vs-human-image-detector",
    )

    return pipeline(
        "image-classification",
        model=model_name,
        device=-1,
    )


def detect_image(image):
    if not getattr(settings, "AI_DETECTOR_ENABLED", False):
        raise RuntimeError("AI image detection is disabled.")

    detector = load_detector()
    predictions = detector(image)

    result = max(predictions, key=lambda item: item["score"])

    return {
        "label": result["label"],
        "score": round(float(result["score"]), 4),
    }
