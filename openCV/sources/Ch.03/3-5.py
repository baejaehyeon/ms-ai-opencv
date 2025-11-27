# 히스토그램 평활화
# 이미지 각 픽셀 값(0~255)의 분포가 넓으면 밝기 또한 영역별 차이가 큼.
# 이 때, 히스토그램 평활화를 사용하여, 전체 밝기 범위를 고르게 활용할 수 있음
# 흑백 사진은 색상이 없고, 각 픽셀에 밝기로 표현하기 때문에, 가능하지만 BGR은 색상이라는 개념이 있어서 왜곡될 수 있음
import cv2 as cv

# 이미지 불러오기 (흑백)
img = cv.imread('Ch.03/dog.jpg', cv.IMREAD_GRAYSCALE)

# 히스토그램 평활화
equalized = cv.equalizeHist(img)

# 결과 디스플레이
cv.imshow('Original Image', img)
cv.imshow('Histogram Equalized Image', equalized)

# 키 입력 시 종료
cv.waitKey(0)
cv.destroyAllWindows()