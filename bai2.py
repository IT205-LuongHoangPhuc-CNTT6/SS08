# (1) Phân tích và thiết kế giải pháp
# Phân tích Input/Output
# Input:
# Lựa chọn menu: Số nguyên (int) từ 1 đến 5.
# Thông tin sản phẩm (Tên shop, Tên sản phẩm, Mô tả, Danh mục, Từ khóa): Chuỗi (string).
# Mã giảm giá, Từ khóa tìm kiếm, Từ khóa thay thế: Chuỗi (string).

# Output:
# Các thông báo lỗi hoặc yêu cầu nhập lại nếu vi phạm bẫy dữ liệu (Edge Cases).
# Dữ liệu chuỗi đã qua xử lý (loại bỏ khoảng trắng, viết hoa/thường, thay thế ký tự).
# Các con số thống kê (độ dài chuỗi, số lượng từ khóa, số lần xuất hiện của từ khóa).

# Đề xuất giải pháp
# Quản lý luồng chương trình: Sử dụng vòng lặp while True để duy trì menu cho đến khi người dùng chọn phím 5 để thoát.
# Xử lý Bẫy dữ liệu (Menu): Sử dụng khối try...except ValueError để bắt lỗi nhập chữ/ký tự đặc biệt thay vì số (Bẫy 4). Sử dụng lệnh if để kiểm tra khoảng giá trị 1-5 (Bẫy 3).
# Xử lý Bẫy dữ liệu (Dữ liệu rỗng): Xây dựng vòng lặp while cục bộ khi nhập Tên shop (Bẫy 1) và Mô tả sản phẩm (Bẫy 2), ép người dùng nhập đúng mới đi tiếp.
# Xử lý chuỗi (String Manipulation):
# .strip(): Loại bỏ khoảng trắng thừa ở 2 đầu.
# .title(): Viết hoa chữ cái đầu mỗi từ.
# .lower(), .upper(): Chuyển đổi toàn bộ thành chữ thường/hoa.
# .split(','): Tách chuỗi từ khóa thành danh sách (List).
# .count() và .replace(): Tìm kiếm tần suất và thay thế từ khóa.
# Biến lưu trữ trạng thái: Khởi tạo một số biến toàn cục trong hàm main() (như current_description, discount_codes) để luân chuyển dữ liệu giữa các chức năng nếu cần.

# Thiết kế thuật toán (Pseudocode)
# Plaintext
# Khởi tạo discount_codes = []
# Khởi tạo current_description = ""

# Vòng lặp (True):
#     Hiển thị Menu (1-5)
#     Nhập choice
#     Nếu choice không phải là số -> Báo lỗi (Bẫy 4), lặp lại.
#     Nếu choice < 1 hoặc choice > 5 -> Báo lỗi (Bẫy 3), lặp lại.
    
#     Nếu choice == 1:
#         Nhập tên shop -> Kiểm tra rỗng (Bẫy 1)
#         Nhập tên sản phẩm
#         Nhập mô tả -> Kiểm tra rỗng (Bẫy 2), gán vào current_description
#         Nhập danh mục
#         Nhập danh sách từ khóa
#         Xử lý chuỗi và in báo cáo.
        
#     Nếu choice == 2:
#         Nhập tên shop -> Kiểm tra rỗng.
#         Tách từ, nối bằng dấu '-', chuyển chữ thường.
#         Nếu không bắt đầu bằng 'shop-' -> Thêm tiền tố 'shop-'.
#         In kết quả.
        
#     Nếu choice == 3:
#         Nhập mã giảm giá.
#         Kiểm tra 6 quy tắc (rỗng, khoảng trắng, độ dài 6-12, in hoa, alphanumeric, bắt đầu bằng SALE).
#         Nếu sai -> In lý do.
#         Nếu đúng -> Thêm vào discount_codes, in danh sách.
        
#     Nếu choice == 4:
#         Nếu current_description rỗng -> Báo lỗi, yêu cầu chạy chức năng 1 trước.
#         Nhập từ khóa tìm kiếm và thay thế.
#         Đếm số lần xuất hiện = current_description.count(tìm_kiếm)
#         Nếu > 0 -> thay thế, in mô tả mới.
#         Nếu = 0 -> Báo không tìm thấy.
        
#     Nếu choice == 5:
#         In "Thoát chương trình", Break vòng lặp.
# (2) Triển khai code 
def main():
    current_description = ""
    discount_codes = []

    while True:
        print("\n" + "="*50)
        print(" HỆ THỐNG KIỂM DUYỆT NỘI DUNG SẢN PHẨM SHOPEE ")
        print("="*50)
        print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
        print("2. Chuẩn hóa tên Shop")
        print("3. Kiểm tra mã giảm giá hợp lệ")
        print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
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
            print("\n--- NHẬP DỮ LIỆU SẢN PHẨM ---")
            
            while True:
                shop_name = input("- Nhập tên shop: ").strip()
                if not shop_name:
                    print("❌ Tên shop không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break
            
            product_name = input("- Nhập tên sản phẩm: ").strip()
            
            while True:
                description = input("- Nhập mô tả sản phẩm: ").strip()
                if not description:
                    print("❌ Mô tả sản phẩm không được rỗng. Vui lòng nhập lại!")
                else:
                    current_description = description  
                    break
            
            category = input("- Nhập danh mục sản phẩm: ").strip()
            keywords_input = input("- Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ").strip()

            clean_shop = shop_name
            clean_product = product_name.title()
            clean_desc = description
            desc_length = len(clean_desc)
            clean_category = category.lower()
            
            keywords_list = [kw.strip() for kw in keywords_input.split(',') if kw.strip()]
            keyword_count = len(keywords_list)

            print("\n--- BÁO CÁO THỐNG KÊ ---")
            print(f"- Tên shop: {clean_shop}")
            print(f"- Tên sản phẩm: {clean_product}")
            print(f"- Mô tả sản phẩm: {clean_desc}")
            print(f"- Độ dài mô tả: {desc_length} ký tự")
            print(f"- Danh mục sản phẩm: {clean_category}")
            print(f"- Danh sách từ khóa: {', '.join(keywords_list) if keywords_list else 'Không có'}")
            print(f"- Số lượng từ khóa: {keyword_count}")
            print(f"- Mô tả (Chữ thường): {clean_desc.lower()}")
            print(f"- Mô tả (Chữ hoa): {clean_desc.upper()}")

        elif choice == 2:
            print("\n--- CHUẨN HÓA TÊN SHOP ---")
            raw_shop_name = input("Nhập tên shop cần chuẩn hóa: ").strip()
            
            if not raw_shop_name:
                print("❌ Tên shop không được bỏ trống.")
                continue
                
            print(f"Tên shop ban đầu: '{raw_shop_name}'")
            
            words = raw_shop_name.lower().split()
            normalized_shop = "-".join(words)
            
            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop
                
            print(f"Tên shop sau khi chuẩn hóa: '{normalized_shop}'")

        elif choice == 3:
            print("\n--- KIỂM TRA MÃ GIẢM GIÁ ---")
            voucher = input("Nhập mã giảm giá: ")
            
            is_valid = True
            error_msg = ""
            
            if not voucher:
                is_valid, error_msg = False, "Mã giảm giá không được rỗng."
            elif " " in voucher:
                is_valid, error_msg = False, "Mã giảm giá không được chứa khoảng trắng."
            elif not (6 <= len(voucher) <= 12):
                is_valid, error_msg = False, "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự."
            elif not voucher.isupper():
                is_valid, error_msg = False, "Mã giảm giá phải được viết hoa toàn bộ."
            elif not voucher.isalnum():
                is_valid, error_msg = False, "Mã giảm giá chỉ được chứa chữ cái và chữ số."
            elif not voucher.startswith("SALE"):
                is_valid, error_msg = False, "Mã giảm giá phải bắt đầu bằng chuỗi SALE."

            if is_valid:
                print("✅ Mã giảm giá hợp lệ.")
                discount_codes.append(voucher)
                print(f"Danh sách mã giảm giá hiện tại: {discount_codes}")
            else:
                print(f"❌ Mã giảm giá không hợp lệ! Lý do: {error_msg}")

        elif choice == 4:
            print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
            if not current_description:
                print("⚠️ Mô tả sản phẩm hiện tại đang rỗng. Vui lòng chạy Chức năng 1 để nhập mô tả trước!")
                continue
                
            print(f"Mô tả sản phẩm hiện tại: \n'{current_description}'\n")
            search_word = input("- Nhập từ khóa cần tìm: ")
            replace_word = input("- Nhập từ khóa thay thế: ")
            
            if not search_word:
                print("❌ Từ khóa cần tìm không được rỗng.")
                continue

            count = current_description.count(search_word)
            
            if count > 0:
                current_description = current_description.replace(search_word, replace_word)
                print(f"\n✅ Số lần xuất hiện của từ khóa: {count}")
                print(f"Mô tả sau khi thay thế:\n{current_description}")
            else:
                print(f"\n❌ Không tìm thấy từ khóa '{search_word}' trong mô tả sản phẩm.")

        elif choice == 5:
            print("\n🚪 Thoát chương trình. Tạm biệt!")
            break

if __name__ == "__main__":
    main()