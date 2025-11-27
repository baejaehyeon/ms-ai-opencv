## 1-1.py 복습

import cv2 as cv
import sys

# 이미지 읽어오기
# 두번 째 인자로, 플래그를 지정하여 흑백으로 읽어올 수 있지만, 소실 발생 가능성이 있어 컬러로 읽어온 후, 이후 변환
img = cv.imread('Ch.02/soccer.jpg')

# 이미지가 없는 경우
if img is None : 
    sys.exit("Img File Not Found")


# 이미지 띄우기 (이미지 이름, 이미지 객체)
cv.imshow('soccer player origin', img)

# 이미지 새 파일로 저장(저장 경로, 이미지 객체)
cv.imwrite('Ch.02/soccer3.jpg', img)

# 사용자 입력 대기
cv.waitKey()

# 윈도우 종료
cv.destroyWindow()