import pyautogui

try:
    while True:
        x, y = pyautogui.position()
        print(f"X: {x:4d} Y: {y:4d}", end="\r")
except KeyboardInterrupt:
    print("\nDone")