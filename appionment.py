import time
import random

import pyautogui

website = "https://payment.ivacbd.com/"
CellNumber = "+8801725588360"
FullName = "Zrliqi Gibssion"
EmailAddress = "zrliqi9224@gmail.com"
PASSWORD = "asdfASDF1234!@#$"

time.sleep(4)

# Typing Website
pyautogui.write(website, interval=0.01)

# Press Enter
pyautogui.press("enter")

print(input("Website Loaded:"))
time.sleep(4)

# Typing CellNumber
pyautogui.write(CellNumber, interval=0.01)

# Press Enter
pyautogui.press("tab")

print(input("CellNumber Loaded:"))
time.sleep(4)

# Typing FullName
pyautogui.write(FullName, interval=0.01)

# Press Enter
pyautogui.press("tab")

print(input("FullName Loaded:"))
time.sleep(4)

# Typing EmailAddress
pyautogui.write(EmailAddress, interval=0.01)

# Press Enter
pyautogui.press("tab")

print(input("EmailAddress Loaded:"))
time.sleep(4)

# Typing PASSWORD
pyautogui.write(PASSWORD, interval=0.01)

# Press Enter
pyautogui.press("tab")

print(input("PASSWORD Loaded:"))
time.sleep(4)

# Typing Conform PASSWORD
pyautogui.write(PASSWORD, interval=0.01)

# Press Enter
pyautogui.press("tab")

print(input("Conform PASSWORD Loaded:"))
time.sleep(4)

for i in range(1, 100):  # Loop 5 times
    print(f"Refresh count: {i}")

    random_number = random.randint(10, 15)
    print(f"Next Reload Will Take {random_number} Second")
    time.sleep(random_number)
    pyautogui.hotkey('ctrl', 'r')

