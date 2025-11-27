## 이미지 컬러 (BRG -> 흑백) 변환

import cv2 as cv
import sys

# 두번 째 인자로, 플래그를 지정하여 흑백으로 읽어올 수 있지만, 소실 발생 가능성이 있어 컬러로 읽어온 후, 이후 변환
img = cv.imread('Ch.02/soccer.jpg')

if img is None : 
    sys.exit("Img File Not Found")

# 이미지 객체 흑백으로 변환
grayImg = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

cv.imshow('soccer player origin', img)
cv.imshow('soccer player convert gray', grayImg)


cv.imwrite('Ch.02/soccer3.jpg', img)
cv.imwrite('Ch.02/soccer4_gray.jpg', grayImg)

cv.waitKey()

cv.destroyWindow()