import cv2
import numpy as np

# Capture video from the webcam
cap = cv2.VideoCapture(0)

# Define the range for blue color in HSV
lower_blue = np.array([100, 150, 0])
upper_blue = np.array([140, 255, 255])

while True:
    # Read a frame from the video
    ret, frame = cap.read()

    # Convert the frame to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create a mask for the blue color
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # Bitwise-AND the mask and the original frame
    res = cv2.bitwise_and(frame, frame, mask=mask)

    # Display the original frame, mask, and the result
    cv2.imshow('Original Frame', frame)
    cv2.imshow('Mask', mask)
    cv2.imshow('Detected Color', res)
