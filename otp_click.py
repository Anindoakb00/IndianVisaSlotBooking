import pyautogui
import time

time_speed = 1

for i in range(100):
    pyautogui.click(x=1301, y=489)
    time.sleep(time_speed)

    pyautogui.click(x=1275, y=520)
    time.sleep(time_speed)

    pyautogui.click(x=1134, y=540)
    time.sleep(time_speed)

    time.sleep(time_speed)
    pyautogui.hotkey('ctrl', 'r')

    time.sleep(4)

