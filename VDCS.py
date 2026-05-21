# Thêm thư viện sys
import sys

print("--- HỆ THỐNG IN SƠ ĐỒ CHỖ HỌC ---")

# nhập số lượng phong học
total_class = int(input("Nhập số lượng phòng học cần kiểm tra: "))

# Kiểm tra số lượng lớp không hợp lệ
if total_class <= 0:
    print("Số lượng phòng học không hợp lệ")
    sys.exit()

# duyệt qua từng phòng học
for room_index in range(1, total_class + 1):
    print(f"--- Kiểm tra Phòng học số {room_index} ---")
    
    # nhập cấu trúc
    rows = int(input("  Nhập số hàng ghế: "))
    seats_per_row = int(input("  Nhập số ghế trên mỗi hàng: "))
    
    # kktra dld < 0
    if rows <= 0 or seats_per_row <= 0:
        print("  [CẢNH BÁO]: Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue  # bỏ
        
    # ktra > 10
    if rows > 10 or seats_per_row > 10:
        print("  [CẢNH BÁO]: Phòng quá lớn. Dừng nhập dữ liệu")
        break  # bẻ gãy thoát dk
        
    # i sơ đồ
    print("  => SƠ ĐỒ CHỖ NGỒI PHÒNG HỌC:")
    for _ in range(rows):
        print("*" * seats_per_row)

print("--- Hoàn tất ---")