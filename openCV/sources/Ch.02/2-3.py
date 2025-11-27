## 이미지 사이즈 변환

import cv2 as cv
import sys


img = cv.imread('Ch.02/soccer.jpg')

if img is None : 
    sys.exit("Img File Not Found")


grayImg = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# dsize=(0,0) : 출력 이미지 크기(픽셀) 직접 지정하지 않고, 비율로 지정하겠다는 의미
# fx, fy : 0.33333 비율
smallGrayImg = cv.resize(img, dsize=(0,0), fx=0.33333, fy=0.33333)


cv.imshow('soccer player origin', img)
cv.imshow('soccer player convert gray', grayImg)

# 이미지 객체 이름 변경하면 여러개 띄울 수 있음
cv.imshow('soccer player small size1', smallGrayImg)
cv.imshow('soccer player small size2', smallGrayImg)
cv.imshow('soccer player small size3', smallGrayImg)

cv.imwrite('Ch.02/soccer3.jpg', img)
cv.imwrite('Ch.02/soccer4_gray.jpg', grayImg)
cv.imwrite('Ch.02/soccer4_small.jpg', smallGrayImg)

cv.waitKey()

cv.destroyWindow()