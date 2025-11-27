
import cv2 as cv

# 마우스 이벤트 콜백 함수
def draw(event, x, y, flags, param) : 
    global drawing_left, drawing_right, img

    # 왼쪽 버튼 클릭 -> 드래그 시작
    if event == cv.EVENT_LBUTTONDOWN :
        drawing_left = True
    
    # 왼쪽 버튼 드래그 중
    elif event == cv.EVENT_MOUSEMOVE and drawing_left :
        # 파란색 원
        cv.circle(img, (x,y), 5, (255,0,0), -1) 

    elif event == cv.EVENT_LBUTTONUP : 
        drawing_left = False

    # 오른쪽 버튼 클릭 -> 드래그 시작
    elif event == cv.EVENT_RBUTTONDOWN :
        drawing_right = True
    
    # 오른쪽 버튼 드래그 중
    elif event == cv.EVENT_MOUSEMOVE and drawing_right :
        # 빨간색 원
        cv.circle(img, (x,y), 5, (0,0,255), -1) 
    elif event == cv.EVENT_RBUTTONUP : 
        drawing_right = False    


img = cv.imread('Ch.02/soccer.jpg')

if img is None : 
    print('Img File not Found')
    exit()

# 드래그 상태 플래그
drawing_left = False
drawing_right = False


# 창 생성 및 마우스 콜백 연결
cv.namedWindow('Draw Circles')
cv.setMouseCallback('Draw Circles', draw)

# 이미지 출력
while True : 
    cv.imshow('Draw Circles', img)
    key = cv.waitKey(1) & 0xFF
    if key == 27 :  #ESC
        break

cv.destroyAllWindows()