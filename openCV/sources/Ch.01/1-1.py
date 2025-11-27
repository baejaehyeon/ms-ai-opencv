import cv2 as cv
import sys

# 이미지 읽어오기
img = cv.imread('Ch.02/soccer.jpg')

# 이미지 미존재 시, 시스템 메세지
if img is None:
    sys.exit('File Not Found')

# numpy.ndarray == 넘파이 배열
# print(type(img))
print(img)

# 이미지 띄우기 (이미지 이름, 이미지 객체)
cv.imshow('Image Display', img)

# 사용자 입력 대기
cv.waitKey()

# 윈도우를 닫기 전에 waitKey()로 이벤트를 처리해야 정상 동작
# 인자로, 이미지 이름 전달할 것.
cv.destroyWindow('Image Display')