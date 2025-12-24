import qrcode
import os
from typing import Optional

# --- CLASS DEFINITION ---
class QRGenerator:
    def __init__(self, version: int = 1, box_size: int = 10, border: int = 4):
        """
        Khởi tạo cấu hình cho QR Code.
        """
        self.version = version
        self.box_size = box_size
        self.border = border

    def create_qr(self, data: str, file_name: str, output_dir: str = "./output", 
                  fill_color: str = "black", back_color: str = "white") -> Optional[str]:
        """
        Sinh và lưu file QR Code.
        """
        try:
            # 1. Cấu hình QR
            qr = qrcode.QRCode(
                version=self.version,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=self.box_size,
                border=self.border,
            )
            
            # 2. Thêm data và vẽ
            qr.add_data(data)
            qr.make(fit=True)
            img = qr.make_image(fill_color=fill_color, back_color=back_color)

            # 3. Tạo folder nếu chưa có
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)

            # 4. Lưu ảnh
            full_path = os.path.join(output_dir, file_name)
            img.save(full_path)
            return full_path

        except Exception as e:
            print(f"[ERROR] Lỗi: {e}")
            return None

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Cấu hình đầu vào
    TARGET_URL = "https://treaty.mofa.gov.vn/vi-vn/"
    FILE_NAME = "my_website_qr.png"
    
    # Khởi tạo object
    my_qr = QRGenerator(version=1, box_size=10, border=4)
    
    print(f"[INFO] Đang tạo QR cho: {TARGET_URL}")
    
    # Thực thi
    path = my_qr.create_qr(TARGET_URL, FILE_NAME, fill_color="black", back_color="white")
    
    if path:
        print(f"[SUCCESS] File đã lưu tại: {path}")