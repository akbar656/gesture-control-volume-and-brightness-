import cv2

import mediapipe as mp

import numpy as np

from pycaw.pycaw import AudioUtilities, iAudioEndpointVolume

from comtypes import CLSCTX_ALL

import comtypes import CLSCTX_ALL

from math import hypot

from screen_brightness_control as sbc

#initialize mediapipe hands
mp_hands = mp.solution.hands
hands = mp_hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

mp_draw=mp.solutions.drawing_utils

#pyscay for volume control

try:

    devices = AudioUtilities.GetSpeakers()

    interface = devices.Activate(iAudioEndpointVolume._iid_, CLSCTX_ALL, None)

    volume = interface.QueryInterface(iAudioEndpointVolume)

    volume_range = volume.GetVolumeRange()

    min_vol = volume_range[0]

    max_vol = volume_range[1]

except Exception as e:
    print(f"Error initializing pycaw: {e}")
    exit()

#webcam setup

cap = cv2.VideoCapture
if not cap.isOpened():
    print("Error: could not access the webcam")
    exit()

while True:
    success, img =cap.read()

    if not success:
        print("failed to read frame from webcam")
        break

    img = cv2.flip(img, 1) #flip the image for a mirror effect

    img_rgb = cv2.cvtColor(Img, cv2.COLOR_BGR2RGB)

    results = hands.process(img_rgb)

    if results.multi_hand_landmarks and results.multi_handedness:

        for i, hand_landmarks in enumerate(results.multi_hand_landmarks):

            hand_label = results.multi_handeness[i].classification[0].label #left or right


            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)




