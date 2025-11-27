import cv2 as cv

# 웹캠 열기 (기본 장치는 0번)
cap = cv.VideoCapture(0)

# 실패 여부 체크
if not cap.isOpened() :
    print('웹캠을 열 수 없습니다')
    exit()

# 캡처된 이미지 저장 리스트
captured_images = [] 

print ("'a' 키 : 한 장 캡처, 'q' 키 : 캡처 이미지 보기 및 종료")

i = 1
while True : 
    ret, frame = cap.read()

    # 팀즈 카메라 끄고 테스트
    if not ret :
        print('프레임을 가져올 수 없습니다. 종료합니다.')
        break

    cv.imshow('Live Video', frame)
    key = cv.waitKey(1) & 0xFF # 입력 키 값
    
    # 캡처
    if key  == ord('a') :
        # 현재 프레임 저장
        copy_img = frame.copy()
        captured_images.append(copy_img)
        cv.imwrite(f'Ch.02/capture{i}.jpg', copy_img)
        print(f'😊 {len(captured_images)} 번째 이미지 캡처됨')
        i+=1
    elif key == ord('q') :
        print(f'😊 총 {len(captured_images)} 장의 이미지가 캡처되었습니다.')
        break

cap.release()
cv.destroyAllWindows()

#캡처된 이미지 하나씩 보여주기
for idx, img in enumerate(captured_images) :
    cv.imshow(f'Captured Image {idx+1}', img)
    cv.waitKey(0) # 아무 키 입력 시, 다음 이미지로


cv.destroyAllWindows()