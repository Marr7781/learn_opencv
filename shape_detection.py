import cv2
import cvzone
import numpy as np
from cvzone.Utils import findContours

#canny edge detector

img = cv2.imread('cat_image.webp')
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#! CANNY
imgCanny = cv2.Canny(gray_img, 50, 150)
# 50 & 150 = lower & upper thresold
#? low threhold tend to retain more edge, more tolerance on the edge
#? high threshold is more selective

#! DILATATION

imgDialated = cv2.dilate(imgCanny, np.ones((3,3), np.uint8), iterations=1)

#? enlarge the are of the foreground
#dilation is used when the edge to too narrow

imgContours, conFound = findContours(img, imgDialated, filter=None, drawCon=True)
# harus ada gambar aslinya & gambar yg gray-scale


img_stack = cvzone.stackImages([img, gray_img, imgDialated, imgCanny, imgContours],3 , 0.5)
#list of img, cols, img scale

cv2.imshow('stakced image', img_stack)
cv2.waitKey(0)







