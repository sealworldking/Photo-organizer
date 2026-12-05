from transformers import pipeline
from PIL import Image

DEFAULT_LABELS = ["food", "landscape", "person", "animal", "document"]

_classifier = None  # 모델은 한 번만 불러오기 위한 변수


def _get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = pipeline(
            "zero-shot-image-classification",
            model="openai/clip-vit-base-patch32",
        )
    return _classifier


def classify_image(path, labels=DEFAULT_LABELS, min_score=0.4):
    """사진 한 장 -> (가장 높은 라벨, 점수 0~1) 반환"""
    image = Image.open(path).convert("RGB")
    results = _get_classifier()(
        image, candidate_labels=labels, hypothesis_template="a photo of {}."
    )
    best = results[0]
    if best["score"] < min_score:
        return "etc", best["score"]
    return best["label"], best["score"]