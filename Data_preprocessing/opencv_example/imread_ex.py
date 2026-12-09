import cv2
import sys
import numpy as np

img = cv2.imread("img/jjonami.png")
print(type(img)) # 타입 확인
print(img.shape) # 이미지 사이즈 확인
#BGR 원점 화소값 확인
print(img[0,0,0], img[0,0,1], img[0,0,2])
if img is None:
    sys.exit('파일을 찾을 수 없습니다.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_resize = cv2.resize(gray, (200, 360)) # dsize(w, h)
img_resize = cv2.resize(img, dsize=(0, 0), fx=0.5, fy=0.5)

cv2.imshow('display', img)
cv2.imshow('img-resize', img_resize)
cv2.imshow('gray-display', gray)
cv2.imshow('gray-display-resize', gray_resize)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.waitKeyEx(0)
cv2.destroyAllWindows()