import cv2

def _to_gray(image):
    if image is None:
        raise ValueError("이미지가 None입니다. read_image()가 제대로 읽었는지 확인하세요.")
    if image.ndim == 2:
        return image
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def blur_score(image):
    gray = _to_gray(image)
    return float(cv2.Laplacian(gray, cv2.CV_64F).var())

def is_blurry(image, threshold=100.0):
    return blur_score(image) < threshold
    
def brightness(image):
    gray = _to_gray(image)
    return float(gray.mean())

def is_dark(image, threshold=50):
    return brightness(image) < threshold
