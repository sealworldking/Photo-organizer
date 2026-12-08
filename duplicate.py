import cv2
import numpy as np
from utils import read_image 

def image_hash(image):
    """9x8로 줄이고 그레이스케일 -> 옆 픽셀끼리 밝기 비교 -> 64비트 정수 (dHash)"""
    resized = cv2.resize(image, (9, 8))
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    
    diff = gray[:, 1:] > gray[:, :-1]
    
    return sum([2 ** i for (i, v) in enumerate(diff.flatten()) if v])

def hamming(h1, h2):
    """두 해시에서 다른 비트 개수 (XOR 연산 후 1의 개수 세기)"""
    return bin(h1 ^ h2).count('1')

def find_duplicates(paths, max_distance=19):
    """비슷한 사진끼리 묶은 리스트 반환"""
    hashes = {}
    
    for path in paths:
        img = read_image(path)
        if img is not None:
            hashes[path] = image_hash(img)
            
    duplicates_list = []
    visited = set()
    
    path_list = list(hashes.keys())
    for i in range(len(path_list)):
        p1 = path_list[i]
        if p1 in visited:
            continue
            
        current_group = [p1]
        for j in range(i + 1, len(path_list)):
            p2 = path_list[j]
            if p2 in visited:
                continue
                
            dist = hamming(hashes[p1], hashes[p2])
            
            if dist <= max_distance:
                current_group.append(p2)
                visited.add(p2)
                
        if len(current_group) > 1:
            duplicates_list.append(current_group)
            
    return duplicates_list
