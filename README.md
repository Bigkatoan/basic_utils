# Basic Python Utilities

Bộ công cụ Python hỗ trợ tự động hóa và xử lý ảnh cơ bản.

## Cài đặt

```bash
pip install pyautogui qrcode[pil]
```
## Tính năng & Hướng dẫn

### 1. Zalo Image Downloader (Auto-click)
Tool tự động click để tải ảnh hàng loạt.

* **Bước 1:** Chạy file `get_pos.py` để lấy tọa độ nút bấm (Download, Next...).
    ```bash
    python zalo-image-downloader/get_pos.py
* **Bước 2:** Nhập tọa độ vừa lấy vào file `config.py`.
* **Bước 3:** Chạy tool.
    ```bash
    python zalo-image-downloader/main.py
    ```
        > **An toàn:** Di chuột nhanh về góc trái trên màn hình `(0,0)` để dừng khẩn cấp.
### 2. QR Code Generator
Tạo mã QR Code từ đường dẫn website.

* Mở file `QR_tool.py` để sửa đường link và tên file output.
* Chạy lệnh:
    ```bash
    python QR-generator/QR_tool.py
    ```
