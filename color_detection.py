import cv2
import cvzone
from cvzone.ColorModule import ColorFinder
from cvzone import findContours

cap = cv2.VideoCapture(0)
# 0 = webcam

myColorFinder = ColorFinder(trackBar=False)
#
hsvVal = {'hmin': 98, 'smin': 51, 'vmin': 153, 'hmax': 179, 'smax': 102, 'vmax': 255}

while True:
    success, img = cap.read()
    if not success:
        break

    imgColor, mask = myColorFinder.update(img, hsvVal) 
# no problem klo hsvValnya kosong, jadi mycolorfinder ambil value dr tracker
# utk pengganti aja, nanti ketika hsv dr wanra yg kita mau udh dpt
# kita input ke hsvVal & akhirnya pak enilai yg hsvVal

    contour_image, conFound = findContours(img, mask) 

    if conFound:
        print(conFound[0]['center']) # print the contour coordinate

    stack_img = cvzone.stackImages([img, imgColor, mask, contour_image], 3, 0.5)


    cv2.imshow('webcam', stack_img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#cap.read() return a tuple [bool, img]
# success >> bool = True






# python color_detection.py  