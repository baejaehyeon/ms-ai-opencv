# 객체와 배경 분리

import cv2 as cv


# 이미지 불러오기 (흑백으로)
img = cv.imread('Ch.03/dog.jpg', cv.IMREAD_GRAYSCALE)

# 오추 이진화 적용
# 밝기를 이용해, 객체와 배경을 구분하므로, 이미지를 읽어올 때 흑백으로 읽어와야 함.
# 255 : 밝은 영역, 0 : 어두운 영역
ret, binary_img = cv.threshold(img, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

print('자동 계산된 임계값  : ', ret) 

# 결과 출력
cv.imshow('Original', img)
cv.imshow('Otsu Thresholding', binary_img)
cv.waitKey(0)
cv.destroyAllWindows()