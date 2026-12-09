import cv2 as cv

## 차량 이미지 불러오기
img = cv.imread('car.jpg')
if img is None:
  print("오류: 차의 사진('car.jpg')을 찾을 수 없습니다.")
  exit()

img_copy = img.copy()
drawing = False
ix, iy = -1, -1  # 박스 시작점 좌표
boxes = []

# 마우스 이벤트 함수
def draw_rectangle(event, x, y, flags, param):
  global ix, iy, drawing, img_copy

  # 1) 마우스 왼쪽 버튼을 누를 때 (시작점 저장)
  if event == cv.EVENT_LBUTTONDOWN:
    drawing = True
    ix, iy = x, y

  # 2) 마우스 움직일 때
  elif event == cv.EVENT_MOUSEMOVE:
    if drawing:
      img_copy = img.copy()  ## 이전 그림 초기화
      cv.rectangle(img_copy, (ix, iy), (x, y), (0, 255, 0), 2)

  # 3) 마우스 왼쪽 버튼 뗄 때
  elif event == cv.EVENT_LBUTTONUP:
    drawing = False
    ### 드래그가 끝난 지점까지 사각형
    cv.rectangle(img_copy, (ix, iy), (x, y), (0, 255, 0), 2)

    ## YOLO 형식) x, y, w, h 계산
    x_min = min(ix, x)
    y_min = min(iy, y)
    w = abs(x - ix)
    h = abs(y - iy)

    ## 클래스 번호는 0 (차), x, y, w, h 저장
    if w > 5 and h > 5:  ## 너무 작은 점 클릭 제외
      boxes.append((0, x_min, y_min, w, h))
      print(
          f'박스 추가 -> 클래스: 0, x: {x_min}, y: {y_min}, w: {w}, h: {h}'
      )


# 윈도우에 마우스 콜백 함수 연결
cv.namedWindow('Car Labeler')
cv.setMouseCallback('Car Labeler', draw_rectangle)

print("마우스로 차를 드래그하여 박스를 그리세요.")
print("      저장하려면 's', 종료하려면 'q'를 누르세요.")

while True:
  cv.imshow('Car Labeler', img_copy)

  key = cv.waitKey(1) & 0xFF

  ## 's'를 누르면 annotated.txt 파일로 저장
  if key == ord('s'):
    with open('annotated.txt', 'w') as f:
      for box in boxes:
        cls, x, y, w, h = box

        f.write(f'class: {cls}\n')
        f.write(f'x, y : {x}, {y}\n')
        f.write(f'w: {w}\n')
        f.write(f'h: {h}\n')
        f.write('--------------------\n')
    print('annotated.txt 파일에 저장되었습니다')

  ## q 입력 시  프로그램 종료
  elif key == ord('q'):
    break

cv.destroyAllWindows()