# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input/Output
# Input:
# Lựa chọn menu: Số nguyên (int) từ 1 đến 5.
# Dữ liệu đơn hàng (Chức năng 1): Tên, Địa chỉ, Ghi chú dạng chuỗi (string). Số điện thoại dạng chuỗi số (string).
# Mã đơn hàng (Chức năng 2): Chuỗi (string).
# Từ khóa tìm kiếm/thay thế (Chức năng 4): Chuỗi (string).

# Output:
# Các chuỗi đã được chuẩn hóa (xóa khoảng trắng, viết hoa chữ cái đầu, in hoa/in thường).
# Chuỗi mã hóa (ẩn số điện thoại với dấu *).
# Các thông báo lỗi tương ứng với 6 bẫy dữ liệu.

# 2. Đề xuất giải pháp
# Kiểm soát luồng chính: Sử dụng vòng lặp while True để hiển thị menu liên tục. Sử dụng khối try...except ValueError để bắt lỗi nhập sai định dạng (chữ, ký tự đặc biệt) cho menu.
# Xử lý dữ liệu rỗng (Bẫy 1): Xây dựng một hàm dùng chung get_non_empty_input() sử dụng vòng lặp while, ép người dùng nhập liệu cho đến khi chuỗi không còn rỗng.
# Xử lý Số điện thoại (Bẫy 2 & 3): Xây dựng hàm validate_phone() để kiểm tra độ dài bằng len() == 10 và chứa toàn số bằng phương thức .isdigit().
# Chuẩn hóa chuỗi (String Manipulation):
# .strip(): Cắt khoảng trắng đầu và cuối.
# .title(): Viết hoa chữ cái đầu mỗi từ.
# .upper(), .lower(): Chuyển đổi chữ hoa, chữ thường.
# .split() kết hợp " ".join(): Xóa các khoảng trắng thừa ở giữa các từ.
# Quản lý trạng thái (Bẫy 4): Dùng biến current_delivery_note khởi tạo ngoài vòng lặp chính. Chức năng 4 sẽ kiểm tra biến này trước khi cho phép tìm kiếm.

# 3. Thiết kế thuật toán (Pseudocode)
# Plaintext
# Khởi tạo current_delivery_note = ""

# HÀM get_non_empty_input(field_name):
#     Vòng lặp:
#         Nhập giá trị
#         Nếu giá trị rỗng -> In lỗi "[field_name] không được bỏ trống" (Bẫy 1)
#         Nếu không rỗng -> Trả về giá trị

# HÀM main():
#     Vòng lặp (True):
#         Hiển thị Menu
#         Nhập choice
#         Nếu choice không phải số -> Lỗi (Bẫy 6), tiếp tục
#         Nếu choice < 1 hoặc > 5 -> Lỗi (Bẫy 5), tiếp tục
        
#         Nếu choice == 1:
#             Nhập 7 trường dữ liệu qua hàm get_non_empty_input
#             Gán current_delivery_note = ghi_chú
#             Chuẩn hóa và in báo cáo (title case cho tên, xử lý khoảng trắng cho địa chỉ)
            
#         Nếu choice == 2:
#             Nhập mã đơn, cắt khoảng trắng, viết hoa.
#             Thay khoảng trắng giữa bằng '-', thêm 'GRAB-' nếu chưa có. In kết quả.
            
#         Nếu choice == 3:
#             Nhập SĐT gửi và SĐT nhận
#             Kiểm tra rỗng -> isdigit() (Bẫy 2) -> len == 10 (Bẫy 3).
#             Cắt chuỗi SĐT: 3 ký tự đầu + "*****" + 2 ký tự cuối. In kết quả.
            
#         Nếu choice == 4:
#             Nếu current_delivery_note rỗng -> In lỗi (Bẫy 4), quay lại menu
#             Nhập từ khóa tìm kiếm và thay thế
#             count = current_delivery_note.count(từ_khóa_tìm_kiếm)
#             Nếu count > 0 -> replace, in kết quả.
#             Nếu count == 0 -> Báo không tìm thấy.
            
#         Nếu choice == 5:
#             Thoát chương trình.
# (2) Triển khai code 
def get_non_empty_input(prompt, field_name):
    """Hàm hỗ trợ nhập dữ liệu và xử lý Bẫy 1 (Dữ liệu rỗng)"""
    while True:
        value = input(prompt).strip()
        if not value:
            print(f"❌ {field_name} không được bỏ trống. Vui lòng nhập lại!")
        else:
            return value

def get_valid_phone(prompt, field_name):
    """Hàm hỗ trợ nhập và kiểm tra định dạng số điện thoại (Xử lý Bẫy 1, 2, 3)"""
    while True:
        phone = get_non_empty_input(prompt, field_name)
        
        if not phone.isdigit():
            print("❌ Số điện thoại không hợp lệ (Chỉ được chứa chữ số).")
            continue
            
        if len(phone) != 10:
            print("❌ Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự.")
            continue
            
        return phone

def main():
    current_delivery_note = ""

    while True:
        print("\n" + "="*50)
        print(" HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS ")
        print("="*50)
        print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
        print("2. Chuẩn hóa mã đơn hàng")
        print("3. Ẩn số điện thoại khách hàng")
        print("4. Tìm kiếm và thay thế từ khóa trong ghi chú")
        print("5. Thoát chương trình")
        print("-" * 50)

        try:
            choice = int(input("Nhập lựa chọn của bạn (1-5): ").strip())
        except ValueError:
            print("❌ Lựa chọn không hợp lệ! Vui lòng chỉ nhập số nguyên.")
            continue

        if choice < 1 or choice > 5:
            print("❌ Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            print("\n--- NHẬP DỮ LIỆU ĐƠN HÀNG ---")
            
            sender_name = get_non_empty_input("- Tên người gửi: ", "Tên người gửi")
            sender_phone = get_valid_phone("- Số điện thoại người gửi: ", "Số điện thoại")
            pickup_address = get_non_empty_input("- Địa chỉ lấy hàng: ", "Địa chỉ lấy hàng")
            
            receiver_name = get_non_empty_input("- Tên người nhận: ", "Tên người nhận")
            receiver_phone = get_valid_phone("- Số điện thoại người nhận: ", "Số điện thoại")
            delivery_address = get_non_empty_input("- Địa chỉ giao hàng: ", "Địa chỉ giao hàng")
            
            delivery_note = get_non_empty_input("- Ghi chú giao hàng: ", "Ghi chú giao hàng")
            current_delivery_note = delivery_note 

            clean_sender_name = " ".join(sender_name.split()).title()
            clean_receiver_name = " ".join(receiver_name.split()).title()
            clean_pickup_addr = " ".join(pickup_address.split())
            clean_delivery_addr = " ".join(delivery_address.split())
            clean_note = delivery_note.strip()
            
            note_length = len(clean_note)
            note_word_count = len(clean_note.split())

            print("\n--- BÁO CÁO ĐƠN HÀNG ---")
            print(f"- Tên người gửi: {clean_sender_name}")
            print(f"- Tên người nhận: {clean_receiver_name}")
            print(f"- Địa chỉ lấy hàng: {clean_pickup_addr}")
            print(f"- Địa chỉ giao hàng: {clean_delivery_addr}")
            print(f"- Ghi chú giao hàng: {clean_note}")
            print(f"- Độ dài ghi chú: {note_length} ký tự")
            print(f"- Số lượng từ trong ghi chú: {note_word_count} từ")
            print(f"- Ghi chú (Chữ thường): {clean_note.lower()}")
            print(f"- Ghi chú (Chữ hoa): {clean_note.upper()}")

        elif choice == 2:
            print("\n--- CHUẨN HÓA MÃ ĐƠN HÀNG ---")
            raw_code = get_non_empty_input("Nhập mã đơn hàng: ", "Mã đơn hàng")
            print(f"Mã đơn hàng ban đầu: '{raw_code}'")
            
            normalized_code = raw_code.upper().strip()
            
            normalized_code = "-".join(normalized_code.split())
            
            if not normalized_code.startswith("GRAB-"):
                normalized_code = "GRAB-" + normalized_code
                
            print(f"Mã đơn hàng sau khi chuẩn hóa: '{normalized_code}'")

        elif choice == 3:
            print("\n--- ẨN SỐ ĐIỆN THOẠI KHÁCH HÀNG ---")
            sender_phone = get_valid_phone("Nhập SĐT người gửi: ", "SĐT người gửi")
            receiver_phone = get_valid_phone("Nhập SĐT người nhận: ", "SĐT người nhận")
            
            masked_sender = sender_phone[:3] + "*****" + sender_phone[-2:]
            masked_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]
            
            print("\nKết quả:")
            print(f"SĐT người gửi: {masked_sender}")
            print(f"SĐT người nhận: {masked_receiver}")

        elif choice == 4:
            print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
            
            if not current_delivery_note:
                print("❌ Chưa có ghi chú giao hàng để tìm kiếm. Vui lòng chạy Chức năng 1 trước!")
                continue
                
            print(f"Ghi chú hiện tại: \n'{current_delivery_note}'\n")
            
            search_word = get_non_empty_input("- Từ khóa cần tìm: ", "Từ khóa cần tìm")
            replace_word = get_non_empty_input("- Từ khóa thay thế: ", "Từ khóa thay thế")
            
            occurrences = current_delivery_note.count(search_word)
            
            if occurrences > 0:
                current_delivery_note = current_delivery_note.replace(search_word, replace_word)
                print(f"\n✅ Số lần xuất hiện của từ khóa: {occurrences}")
                print(f"Ghi chú đơn hàng sau khi thay thế:\n{current_delivery_note}")
            else:
                print(f"\n❌ Không tìm thấy từ khóa '{search_word}' trong ghi chú.")

        elif choice == 5:
            print("\n🚪 Thoát chương trình. Chúc bạn làm việc hiệu quả!")
            break

if __name__ == "__main__":
    main()