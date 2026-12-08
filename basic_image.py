import cv2
import numpy as np
import matplotlib.pyplot as plt


img = cv2.imread('cat_image.webp', cv2.IMREAD_COLOR)
#cv2.imread(filename, flags) >> 
# flags: cv2.IMREAD_COLOR, cv2.IMREAD_GRAYSCALE, cv2.IMREAD_UNCHANGED

print(img.shape) #formatnya (height, width, channel)

cv2.imshow('pict',img) #'pict' = the title
cv2.waitKey(0) # 0 = hold until user intervene


cv2.imwrite('output.jpg', img, [cv2.IMWRITE_WEBP_QUALITY, 30])
# parameter: (filename, file, params (list of specific format))
# return true klo success

#! 1.data inspection

cat_img = cv2.imread('cat_image_2.jpg')

print(cat_img.shape)

height, width, channels = cat_img.shape

print(width)
print(channels)

if channels == 3:
    to_rgb = cv2.cvtColor(cat_img, cv2.COLOR_BGR2RGB)

cv2.imshow('random-cat',to_rgb)
cv2.waitKey(0)

plt.imshow(to_rgb)
plt.show()