class Config:
    # Số lần lặp lại (số lượng ảnh muốn tải)
    LOOP_COUNT = 800
    
    # Thời gian nghỉ giữa các lần click (giây)
    DELAY_BETWEEN_CLICKS = 0.5
    
    # Thời gian chờ ảnh load sau khi bấm Next
    WAIT_FOR_LOAD = 0.5

    # DANH SÁCH TỌA ĐỘ (X, Y) - Thay số bạn lấy được ở bước 1 vào đây
    # Ví dụ: Point(x=100, y=200)
    CLICK_POINTS = [
        {"name": "Download", "x": 2635, "y": 790},  # Vị trí nút Tải xuống
        {"name": "Save", "x": 2520, "y": 445},  # Vị trí nút Next
        {"name": "Confirm",    "x": 2800, "y": 420},
        {"name": "Next",    "x": 3310, "y": 420},  # Vị trí thứ 3 (nếu cần)
    ]