from time import time
import cv2
import sys
import numpy as np

img = cv2.imread("img/jjonami.png")

if img is None:
    sys.exit('파일을 찾을 수 없습니다.')

print(type(img)) # 타입 확인
print(img.shape) # 이미지 사이즈 확인
#BGR 원점 화소값 확인
print(img[0,0,0], img[0,0,1], img[0,0,2])

height, width = img.shape[:2]

p2p_arr = np.zeros((height, width), dtype=np.uint8)

start = time()
for h in range(height):
    for w in range(width):
        b = img[h, w, 0]
        g = img[h, w, 1]
        r = img[h, w, 2]

        p2p_arr[h, w] = int(round(0.299 * r + 0.587 * g + 0.114 * b))
end = time()
print(f'{end - start} seconds')

start = time()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
end = time()
print(f'opencv convert color: {end - start} seconds')

gray_resize = cv2.resize(gray, (200, 360)) # dsize(w, h)
img_resize = cv2.resize(img, dsize=(0, 0), fx=0.5, fy=0.5)

cv2.imshow('display', img)
cv2.imshow('img-resize', img_resize)
cv2.imshow('gray-display', gray)
cv2.imshow('gray-p2p', p2p_arr)

cv2.waitKey(0)
cv2.destroyAllWindows()
