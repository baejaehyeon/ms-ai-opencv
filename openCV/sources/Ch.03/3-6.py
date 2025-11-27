# 가우시안 블러링
# 주변 픽셀의 값을 가중 평균하여, 이미지를 부드럽게 만드는 필터

"""
목적                    설명
---------------------------------------------------------------------------
노이즈 제거             사진의 작은 점이나 잡음 줄이기 위함
에지 검출 전처리         Sobel, Canny 등 에지 검출 전에 적용하면 의미없는 노이즈를 억제
이미지 디테일 억제       너무 날카로운 이미지, 세세한 구조를 흐려서 전반적 구조 파악에 도움
배경 흐림 효과           심도 효과 등 시각적 효과
다운샘플링 전처리        이미지 크기를 줄이기 전에 블러링하여 aliasing 방지

"""

import cv2 as cv

# 이미지 불러오기 (흑백)
img = cv.imread('Ch.03/dog.jpg', cv.IMREAD_GRAYSCALE)

# 히스토그램 평활화
blurred = cv.GaussianBlur(img, (5,5), 0)

# 결과 디스플레이
cv.imshow('Original Image', img)
cv.imshow('Gaussian Blurred Image', blurred)

# 키 입력 시 종료
cv.waitKey(0)
cv.destroyAllWindows()