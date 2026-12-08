import cv2
import numpy as np
import matplotlib.pyplot as plt

#[y1:y2, x1:x2]
img = cv2.imread('cat_image.webp')
#from y1 to y2, from x1 to x2

img_crop = img[0:150, 0:150]

cv2.imshow('cat', img_crop)
cv2.waitKey(0)