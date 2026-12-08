import cv2
import cvzone
import numpy as np
from cvzone.Utils import findContours

#canny edge detector

img = cv2.imread('cat_image.webp')
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

imgCanny = cv2.Canny(gray_img, 50, 150)
kernel = np.ones((5, 5), dtype=np.uint8)
imgDialated = cv2.dilate(imgCanny, kernel, iterations=1)

imgContours = findContours(img, imgDialated, filter=None, draw=True)

img_stack = cvzone.stackImages([img, gray_img, imgDialated, imgCanny], 2, 0.5)
#list of img, cols, img scale

cv2.imshow('stakced image', img_stack)
cv2.waitKey(0)







