# -*- coding: utf-8 -*-
"""
Created on Sun Apr 19 10:11:45 2026

@author: User
"""
 
import cv2

#try to open tje camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error:could not find your camera")
else:
    print("Success! Your camera is working.")
    
    
#Take 1 photot andshow it 
ret, frame = cap.read()
cv2.imshow("Test photo", frame)
#wait for you to press akey , then close
cv2.waitKey(1000)
cv2.destroyAllwindows()
cap.release()