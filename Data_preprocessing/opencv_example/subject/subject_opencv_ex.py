import cv2 as cv

# -------------------------------------------------------------
# 1. 이미지 및 동영상 파일 로드
# -------------------------------------------------------------
img1 = cv.imread('photo1.jpg')
img2 = cv.imread('photo2.jpg')

if img1 is None or img2 is None:
  print("오류: 사진 파일('photo1.jpg', 'photo2.jpg')을 찾을 수 없습니다.")
  exit()

# 창 이름 미리 생성
cv.namedWindow('Img1')
cv.namedWindow('Img2')


# -------------------------------------------------------------
# 마우스 콜백 함수 (클릭하면 사각형/원 크게 그리기)
# -------------------------------------------------------------
def mouse_callback(event, x, y, flags, param):
  target_img = param
  if event == cv.EVENT_LBUTTONDOWN:
    # 왼쪽 클릭: 사각형 (크기 키움)
    cv.rectangle(target_img, (x - 80, y - 60), (x + 80, y + 60), (0, 255, 0), 3)
  elif event == cv.EVENT_RBUTTONDOWN:
    # 오른쪽 클릭: 원 (크기 키움)
    cv.circle(target_img, (x, y), 50, (0, 0, 255), 3)


# Img1과 Img2에 마우스 이벤트 연결
cv.setMouseCallback('Img1', mouse_callback, img1)
cv.setMouseCallback('Img2', mouse_callback, img2)

# -------------------------------------------------------------
# 서로 다른 창에 이미지 2개 디스플레이
# -------------------------------------------------------------
cv.imshow('Img1', img1)
cv.imshow('Img2', img2)

# -------------------------------------------------------------
# 0.1, 0.3, 0.5, 0.8 비율로 축소한 영상 4개를 각각 다른 창에 디스플레이
# -------------------------------------------------------------
for r in [0.1, 0.3, 0.5, 0.8]:
  scaled_img = cv.resize(img1, (0, 0), fx=r, fy=r)
  cv.imshow(f'Scale {r}', scaled_img)

# -------------------------------------------------------------
# 'Img2'(고양이 사진) 위에 'laugh' 글자와 사각형, 화살표 그리기
# -------------------------------------------------------------
# 1) 목표 사각형 위치 조정 (숫자 바꿔가며 위치 조정)
rx1, ry1, rx2, ry2 = 220, 180, 460, 400  # (좌상단 x,y, 우하단 x,y)
cv.rectangle(img2, (rx1, ry1), (rx2, ry2), (0, 0, 255), 3)

# 2) 화살표와 'laugh' 글자 위치 설정
arrow_start = (200, 120)  # 글자가 시작될 위치
arrow_end = ((rx1 + rx2) // 2, ry1)  # 사각형 윗변 중앙

cv.putText(
    img2,
    'laugh',
    (arrow_start[0], arrow_start[1] - 15),
    cv.FONT_HERSHEY_SIMPLEX,
    1.0,
    (255, 0, 0),
    3,
)
cv.arrowedLine(img2, arrow_start, arrow_end, (255, 0, 0), 3, tipLength=0.4)

# -------------------------------------------------------------
# 동영상 로드 및 재생 (키보드로 'g', 'c' 제어)
# -------------------------------------------------------------
cap = cv.VideoCapture('video1.mp4')
if not cap.isOpened():
  print("경고: 동영상 파일('video1.mp4')을 찾을 수 없습니다.")

is_gray = False

while cap.isOpened():
  ret, frame = cap.read()
  if not ret:
    break  # 동영상이 끝나면 종료

  # 'g' 입력 시 명암영상(흑백), 'c' 입력 시 컬러영상
  if is_gray:
    display_frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
  else:
    display_frame = frame

  # 동영상 창 띄우기
  cv.imshow('Video Playback', display_frame)

  # 이미지 창들의 x 버튼(닫기)이 눌렸는지 확인
  if (
      cv.getWindowProperty('Img1', cv.WND_PROP_VISIBLE) < 1
      or cv.getWindowProperty('Img2', cv.WND_PROP_VISIBLE) < 1
  ):
    break

  # 이미지 창 갱신
  cv.imshow('Img1', img1)
  cv.imshow('Img2', img2)


  key = cv.waitKey(25) & 0xFF
  if key == ord('q'):  # 'q' 누르면 종료
    break
  elif key == ord('g'):  # 'g' 누르면 흑백
    is_gray = True
  elif key == ord('c'):  # 'c' 누르면 컬러
    is_gray = False


cap.release()
cv.waitKey(0)
cv.destroyAllWindows()