import pyautogui
import time
from config import Config

class SimpleClicker:
    def __init__(self):
        # Fail-safe: Di chuột nhanh về góc trái trên cùng màn hình sẽ kill tool ngay lập tức
        pyautogui.FAILSAFE = True
        self.points = Config.CLICK_POINTS

    def run(self):
        print(f">>> Tool sẽ bắt đầu sau 3 giây. Hãy chuyển sang cửa sổ Zalo.")
        print(">>> Di chuột về góc trái trên cùng (0,0) để dừng khẩn cấp.")
        time.sleep(3)
        
        for i in range(Config.LOOP_COUNT):
            print(f"--- Đang tải ảnh thứ {i+1}/{Config.LOOP_COUNT} ---")
            
            for point in self.points:
                self._click_point(point)
            
            # Chờ ảnh tiếp theo load xong mới lặp lại
            time.sleep(Config.WAIT_FOR_LOAD)

        print(">>> Hoàn tất!")

    def _click_point(self, point_data):
        x = point_data["x"]
        y = point_data["y"]
        name = point_data["name"]
        
        pyautogui.click(x, y)
        print(f"[CLICK] {name} tại ({x}, {y})")
        time.sleep(Config.DELAY_BETWEEN_CLICKS)

if __name__ == "__main__":
    bot = SimpleClicker()
    try:
        bot.run()
    except pyautogui.FailSafeException:
        print("\n[STOP] Đã kích hoạt chế độ dừng khẩn cấp (FailSafe).")
    except KeyboardInterrupt:
        print("\n[STOP] Người dùng dừng tool.")