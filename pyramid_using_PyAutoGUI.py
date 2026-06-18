import pyautogui
import time

n = int(input("Enter the number for pyramid: "))

print("You have 5 seconds to click on the window where you want to type the pyramid...")
time.sleep(5)

for i in range(1, n + 1):
    stars = "#" * (2 * i - i)
    # print(stars)
    pyautogui.press('enter')
    pyautogui.write(stars)