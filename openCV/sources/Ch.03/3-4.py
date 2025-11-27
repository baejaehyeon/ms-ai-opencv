# 감마 (밝기) 보정

import cv2 as cv
import sys
import numpy as np

# 밝기 보정 함수 (단일 이미지 처리)
def adjust_gamma(image, gamma) :
    image1 = image / 255.0
    # image1의 모든 요소값의 gamma승이므로, gamma가 0이면 모든 값이 1로 통일됨
    return np.uint8(255*(image1**gamma))

# 이미지 불러오기
img = cv.imread('Ch.03/dog.jpg')

if img is None : 
    sys.exit('이미지가 존재하지 않습니다.')

img = cv.resize(img, (300, 300))

# 감마 값 리스트
# 0 : 최대 밝기(모두 흰색) , 1 : 원본
gammas = [0, 0.5, 1, 2, 3]

# 각 감마값에 대해 이미지 처리 및 표시 
for gamma in gammas :
    adjusted = adjust_gamma(img, gamma)
    window_name = f'Gamma {gamma}'
    cv.imshow(window_name, adjusted)


# 키 입력 시, 창 닫기
cv.waitKey(0)
cv.destroyAllWindows()