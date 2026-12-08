import cv2
import cvzone
import numpy as np
from cvzone import findContours

img = cv2.imread('cat_image.webp')
rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
canny_img = cv2.Canny(gray_img, 200, 300)
dilated_img = cv2.dilate(canny_img, np.ones((3,3), np.uint8), iterations = 1)
#(5,5) >> higher = bolder

contour_img, conFound = findContours(img, dilated_img, filter = None, drawCon = True)

stacked_img = cvzone.stackImages([img, rgb_img, gray_img, canny_img, dilated_img, contour_img], 3, 0.5)


cv2.imshow('cat', stacked_img)
cv2.waitKey(100000)



