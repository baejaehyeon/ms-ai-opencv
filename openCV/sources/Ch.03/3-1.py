# B, G, R 분리

import cv2 as cv
import numpy as np

# 1. 이미지 불러오기
img = cv.imread('Ch.03/dog.jpg')

if img is None : 
    raise FileNotFoundError("이미지 파일을 찾을 수 없습니다.")

# 2. 이미지 출력 (OpenCV는 BGR 그대로 출력)
# 이미지 정보가 3차원 리스트에 담겨 있고, 각 Depth에는 순차적으로 B, G, R에 대한 정보가 들어있음
# img [행, 열, 깊이]
print(img[:, 0, :])
cv.imshow('Original Image', img)
cv.imshow('Blue Channel', img[:, :, 0])     # Blue
cv.imshow('Green Channel', img[:, :, 1])    # Green
cv.imshow('Red Image', img[:, :, 2])        # Red

# 키 입력 대기 후 창 닫기
cv.waitKey(0)
cv.destroyAllWindows()