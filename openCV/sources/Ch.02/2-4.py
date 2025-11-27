## 이미지에 도형과 글씨 추가

import cv2 as cv
import sys


img = cv.imread('Ch.02/girl.jpg')

if img is None : 
    sys.exit("Img File Not Found")


#grayImg = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

img = cv.resize(img, dsize=(0,0), fx=0.5, fy=0.5)


# 이미지에 사각형 그리기
# (165, 235) : 이미지 왼쪽 위 좌표
# (265, 320) : 이미지 왼쪽 위 좌표
# (255,0,0)  : BGR 색상
# thickness : 테두리 굵기
cv.rectangle(img, (165, 235), (265, 320), color=(255,0,0), thickness=3)

# 이미지에 텍스트 작성
# org : 텍스트 위치
# fontFace : 폰트 종류
# thickness : 굵기
cv.putText(img, 'Hello openCV', org=(165, 225), fontFace=cv.FONT_HERSHEY_SIMPLEX, fontScale=0.5, color=(0, 255, 0), thickness=1)

cv.imshow('girl original', img)

#cv.imwrite('Ch.02/soccer3.jpg', img)

cv.waitKey()

cv.destroyWindow()