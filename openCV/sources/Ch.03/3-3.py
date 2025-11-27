# 텍스트 침식, 팽창, 열림, 닫힘

import cv2 as cv
import numpy as np

# 1. 빈 흰 캔버스 생성
# 행 200, 열 600 픽셀에 흰색(255)으로 채움
canvas = np.ones((200, 600), dtype=np.uint8) * 255

# 2. 'Signature' 텍스트를 붓글씨 느낌으로 그린다
# cv.putText(캔버스, 텍스트, 텍스트 시작 위치, 폰트, 크기비율, 글자색상, 두께, 안티앨리어싱[가장 자리 부드럽게])
cv.putText(canvas, 'Signature', (30, 130), cv.FONT_HERSHEY_SCRIPT_SIMPLEX, 4, (0,), 8, cv.LINE_AA)

# 3. 이미지 이진화 (글씨 흰색으로, 배경은 검정으로 반전)
# 127 미만은 검정, 127 이상은 흰색을 반전시킴. 127 미만은 흰색으로, 이상은 검정으로 채워 글씨는 흰색, 배경은 검정색으로 채움
_, binary = cv.threshold(canvas, 127, 255, cv.THRESH_BINARY_INV)

# 4. 모폴로지용 커널 생성 (원형, 크기 7*7)
# 반지름 3픽셀의 원형 브러시 생성
kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (7,7))

# 5. 모폴로지 연산 수행
erosion = cv.erode(binary, kernel, iterations=1)            # 침식 : 외곽을 깎음(배경이 침투)
dilation = cv.dilate(binary, kernel, iterations=1)          # 팽창 : 외곽을 확장(배경에 침투)
opening = cv.morphologyEx(binary, cv.MORPH_OPEN, kernel)    # 열림 : 침식 후, 팽창
closing = cv.morphologyEx(binary, cv.MORPH_CLOSE, kernel)   # 닫힘 : 팽창 후, 침식

# 6. 결과 출력
cv.imshow('original', binary)
cv.imshow('erosion', erosion)
cv.imshow('dilation', dilation)
cv.imshow('opening', opening)
cv.imshow('closing', closing)

cv.waitKey(0)
cv.destroyAllWindows()