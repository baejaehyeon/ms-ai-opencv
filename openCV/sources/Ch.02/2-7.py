import cv2 as cv

# 웹캠 열기 (기본 장치는 0번)
cap = cv.VideoCapture(0)

# 실패 여부 체크
if not cap.isOpened() :
    print('웹캠을 열 수 없습니다')
    exit()

while True : 
    ret, frame = cap.read()

    # 팀즈 카메라 끄고 테스트
    if not ret :
        print('프레임을 가져올 수 없습니다. 종료합니다.')
        break

    cv.imshow('Live Video', frame)

    # 키보드에서 'q'를 누르면 루프 종료
    if cv.waitKey(1) & 0xFF == ord('q') :
        break


# 사용한 자원 반환
cap.release()
cv.destroyAllWindows()