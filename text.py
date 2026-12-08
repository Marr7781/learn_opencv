import numpy as np
import matplotlib.pyplot as plt
import cv2

img = cv2.imread('cat_image.webp')

text_img = cv2.putText(img, 'cat say hello', (50, 30), cv2.FONT_HERSHEY_COMPLEX, 0.5, (200, 0, 0), 2)
#100, 200 (posisi y,x)
#(img, text, position, font, fotnscale, color(bgr), thickness)

cv2.imshow('cat', text_img)
cv2.waitKey(0)