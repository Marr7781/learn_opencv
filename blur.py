import cv2
import numpy as np
import matplotlib.pyplot as plt

#! blurring


img = cv2.imread('cat_image.webp')
blur_img = cv2.GaussianBlur(img, (15,15), 0)
# 15,15 = kernel size (how much blur), 0 = sigmax
#sigmax makin besar = makin kuat

cv2.imshow('cat', blur_img)
cv2.waitKey(0)