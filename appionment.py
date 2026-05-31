import time
import random

import pyautogui

website = "https://appointment.ivacbd.com/"
CellNumber = "01302795830"
FullName = "Zrliqi Gibssion"
EmailAddress = "zrliqi9224@gmail.com"
PASSWORD = "Tushar12@"

time.sleep(4)

speed = 4


pyautogui.write(website, interval=0.01)

# Press Enter
pyautogui.press("enter")

print("Website Loaded:")
# print(input("Website Loaded:"))
time.sleep(speed)


pyautogui.click(x=1258, y=450)

# Press Enter
pyautogui.press("enter")

print("Close Notice:")
# print(input("Close Notice:"))
time.sleep(speed)


pyautogui.click(x=1258, y=238)

# Press Enter
pyautogui.press("enter")

print("Close 2nd Notice:")
# print(input("Close 2nd Notice:"))


pyautogui.click(x=1013, y=715)
# Press Enter
pyautogui.press("enter")
print("Take Appointment:")
# print(input("Take Appointment:"))
time.sleep(speed)

pyautogui.click(x=1175, y=491)
pyautogui.write(CellNumber, interval=0.01)

# Press Enter
print("Enter Number:")
# print(input("Enter Number:"))
time.sleep(speed)

pyautogui.press("tab")

pyautogui.click(x=1183, y=581)
pyautogui.write(PASSWORD, interval=0.01)

# Press Enter
print("Enter Password:")
# print(input("Enter Password:"))
time.sleep(4)

pyautogui.click(x=1378, y=770)
pyautogui.write(PASSWORD, interval=0.01)

# Press Enter
print("Sign In:")
time.sleep(4)

for i in range(10):
    time.sleep(4)
    pyautogui.click(x=1378, y=770)
