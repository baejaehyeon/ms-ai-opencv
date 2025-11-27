## 이미지에 마우스 이용하여 사각형 그리기

import cv2 as cv
import sys

# 전역 변수
drawing = False             # 마우스 클릭 상태 저장 (True : 마우스 누르고 있는 드래그 상태)
start_point = (-1, -1)      # 시작점
end_point = (-1, -1)        # 끝점

# 마우스 콜백 함수 정의
def draw_rectangle(event, x, y, flags, param) : 
    global drawing, start_point, end_point, img, temp_img

    if event == cv.EVENT_LBUTTONDOWN :
        drawing = True
        start_point = (x, y)
        end_point = (x, y)
        temp_img = img.copy() # 드래그 시작 시, 이미지 복사
    elif event == cv.EVENT_MOUSEMOVE :
        if drawing : 
            end_point = (x, y)
            temp_img = img.copy() # 이전 사각형을 보이지 않게 하기 위해, 이미지를 덧씌움
            cv.rectangle(temp_img, start_point, end_point, (255, 0, 0), 2)
    elif event == cv.EVENT_LBUTTONUP : 
        drawing = False
        end_point = (x, y)
        cv.rectangle(img, start_point, end_point, (255, 0, 0), 2)
        temp_img = img.copy() # 이후 사각형 추가 시, 현재 그려진 사각형도 보이게 하기 위함

img = cv.resize(cv.imread('Ch.02/girl.jpg'), dsize=(0,0), fx=0.5, fy=0.5)


if img is None : 
    sys.exit("Img File Not Found")

temp_img = img.copy()

# 윈도우 생성 및 마우스 콜백 등록
cv.namedWindow('Draw Rectangle')

# 마우스 관련 이벤트 발생 시, 함수 호출
cv.setMouseCallback('Draw Rectangle', draw_rectangle)

# 이미지 표시
while True : 
    cv.imshow('Draw Rectangle', temp_img)
    key = cv.waitKey(1) & 0xFF
    if key == 27 : # Esc 키 입력
        break

cv.destroyAllWindows()
