# 엠보싱 : 이미지의 윤곽(에지, 경계선)을 강조하면서 음영을 주어 입체감을 표현하는 기법
# 특징 : 회색톤 이미지로 바뀌며, 밝고 어두운 음영을 통해 입체감 표현함

import cv2 as cv
import numpy as np

# 이미지 불러오기 (흑백)
img = cv.imread('Ch.03/girl.jpg', cv.IMREAD_GRAYSCALE)
img = cv.resize(img, dsize=(0,0), fx=0.5, fy=0.5)

# 엠보싱 커널 정의
kernel = np.array([[-2, -1, 0],
                   [-1, 1, 1],
                   [0, 1, 2]], dtype=np.float32)

# 필터 적용
embossed = cv.filter2D(img, -1, kernel)

# 결과 디스플레이
cv.imshow('Original Image', img)
cv.imshow('Embossed Image', embossed)

# 키 입력 시 종료
cv.waitKey(0)
cv.destroyAllWindows()