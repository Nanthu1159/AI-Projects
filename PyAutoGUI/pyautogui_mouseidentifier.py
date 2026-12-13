import time
import pyautogui

print("Move your mouse over the target element. Press Ctrl+C to stop.")
try:
    while True:
        x, y = pyautogui.position()
        print(f"\rCurrent position -> X: {x:4d}, Y: {y:4d}", end="", flush=True)
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nStopped.")