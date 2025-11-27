import cv2 as cv

# 이미지 불러오기
img = cv.imread('Ch.03/dog.jpg')

# 크기 지정
new_size = (img.shape[1]*2, img.shape[0]*2)

# INTER_NEARSET : 최근방 이웃 보간법, 빠르지만 이미지가 확대될 때 계단 현상발생
# INTER-LINEAR : 선형 보간법, 더 부드러운 이미지 확장 제공
# INTER_CUBIC : 3차 보간법으로, 이미지 확장 시, 매우 부드러운 결과를 얻을 수 있지만 계산량 많음
res_nearest = cv.resize(img ,new_size, interpolation=cv.INTER_NEAREST)
res_linear = cv.resize(img ,new_size, interpolation=cv.INTER_LINEAR)
res_cubic = cv.resize(img ,new_size, interpolation=cv.INTER_CUBIC)

cv.imshow('Original', img)
cv.imshow('INTER_NEAREST', res_nearest)
cv.imshow('INTER_LINEAR', res_linear)
cv.imshow('INTER_CUBIC', res_cubic)

cv.waitKey(0)
cv.destroyAllWindows()