import cv2
import mediapipe as mp
import webbrowser
import time
import os
import pyautogui

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
gesture = ""
last_action_time = 0

def is_l_gesture(lm):
    return (lm[8].y < lm[6].y and abs(lm[4].x - lm[2].x) > 0.1 and
            lm[12].y > lm[10].y and lm[16].y > lm[14].y and lm[20].y > lm[18].y)

def is_thumbs_up(lm):
    return (lm[4].y < lm[3].y < lm[2].y and
            lm[8].y > lm[6].y and lm[12].y > lm[10].y and
            lm[16].y > lm[14].y and lm[20].y > lm[18].y)

def is_peace_gesture(lm):
    return (lm[8].y < lm[6].y and lm[12].y < lm[10].y and
            lm[16].y > lm[14].y and lm[20].y > lm[18].y and lm[4].x < lm[2].x)

def is_ok_gesture(lm):
    dist = ((lm[4].x - lm[8].x) ** 2 + (lm[4].y - lm[8].y) ** 2) ** 0.5
    return (dist < 0.05 and lm[12].y < lm[10].y and
            lm[16].y < lm[14].y and lm[20].y < lm[18].y)

def is_fist(lm):
    return all([lm[4].y > lm[2].y, lm[8].y > lm[6].y,
                lm[12].y > lm[10].y, lm[16].y > lm[14].y, lm[20].y > lm[18].y])

def is_open_palm(lm):
    return (lm[4].x > lm[2].x and lm[8].y < lm[6].y and
            lm[12].y < lm[10].y and lm[16].y < lm[14].y and lm[20].y < lm[18].y)

def is_point_gesture(lm):
    return (lm[8].y < lm[6].y and
            lm[12].y > lm[10].y and lm[16].y > lm[14].y and
            lm[20].y > lm[18].y and lm[4].x > lm[2].x)

def is_call_me_gesture(lm):
    return (lm[4].x < lm[2].x and lm[8].y > lm[6].y and
            lm[12].y > lm[10].y and lm[16].y > lm[14].y and lm[20].y < lm[18].y)

def is_stop_gesture(lm):
    return (lm[4].x < lm[2].x and
            all(lm[i].y < lm[i - 2].y for i in [8, 12, 16, 20]))

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)
            lm_list = [lm for lm in handLms.landmark]

            if len(lm_list) == 21 and time.time() - last_action_time > 2:
                if is_l_gesture(lm_list):
                    gesture = "L Gesture - Opening GitHub"
                    webbrowser.open("https://github.com")

                elif is_thumbs_up(lm_list):
                    gesture = "Thumbs Up - Opening YouTube"
                    webbrowser.open("https://youtube.com")

                elif is_peace_gesture(lm_list):
                    gesture = "Peace ✌️ - Opening File Explorer"
                    os.startfile("C:\\")

                elif is_ok_gesture(lm_list):
                    gesture = "OK 👌 - Opening Google"
                    webbrowser.open("https://www.google.com")

                elif is_fist(lm_list):
                    gesture = "Fist ✊ - Minimize All Windows"
                    pyautogui.hotkey('win', 'd')

                elif is_open_palm(lm_list):
                    gesture = "Open Palm 🖐️ - Show Desktop"
                    pyautogui.hotkey('win', 'd')

                elif is_point_gesture(lm_list):
                    gesture = "Point 👉 - Opening WhatsApp Web"
                    webbrowser.open("https://web.whatsapp.com")

                elif is_call_me_gesture(lm_list):
                    gesture = "Call Me 🤙 - Opening LinkedIn"
                    webbrowser.open("https://www.linkedin.com")

                elif is_stop_gesture(lm_list):
                    gesture = "Stop ✋ - Opening Chrome"
                    os.system("start chrome")

                last_action_time = time.time()

    cv2.putText(img, gesture, (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)
    cv2.imshow("Gesture Recognition", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
