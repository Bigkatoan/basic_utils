import pyautogui
import time
import os

def main():
    print(">>> Đang theo dõi tọa độ chuột.")
    print(">>> Di chuyển chuột đến vị trí cần bấm và ghi lại số X, Y.")
    print(">>> Nhấn Ctrl + C để dừng.\n")
    
    try:
        while True:
            x, y = pyautogui.position()
            # In đè lên dòng cũ để dễ nhìn
            print(f"Position: X={x}, Y={y}".ljust(30), end="\r")
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\n>>> Đã dừng.")

if __name__ == "__main__":
    main()