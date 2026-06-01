while True:
    print("===Hệ thống quản lý nội dung tiktok===")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hastag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát!")

    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            account_name = input("Nhập vào tên Tài khoản: ")
            title = input("Nhập vào tiêu đề: ")
            description = input("Nhập vào mô tả: ")
            list_hastag = input("Nhập vào d/s Hastag: ")

            print(f"Tên tài khoản: {account_name.strip()}")
            print(f"Tiêu đề: {title.title().strip()}")
            print(f"Mô tả: {description.strip()}")
            print(f"Dộ dài mô tả của video: {len(description)}")
            count_space = description.count(" ")
            print(f"Số lượng từ trong mô tả: {count_space + 1}")
            temp_list = list_hastag.split(",")
            new_list_hastag = "".join(temp_list)
            print(f"Danh sách hastag sau khi chuẩn hóa khoảng trắng: {list_hastag.strip()}")
            count_hastag = list_hastag.split(",")
            print(f"Số lượng hastag: {len(count_hastag)}")
            print(f"Mô tả video được chuyển hóa thành thường: {description.upper()}")
        case "2":
            print(f"Tên tài khoản ban đầu: {account_name}")
            print(f"Tên tài khoản được chuẩn hóa: {"@"+ account_name.lower()}")
        case "3":
            new_hastag = input("Nhập vào hastag mới: ")
            if (len(new_hastag) == 0):
                print("Không được để trống!!!")
            elif (not new_hastag.startswith("#")):
                print("Phải bắt đầu bằng dấu thăng (#)")
            elif (" " in new_hastag):
                print("Không được chứa khoảng trắng !!!")
            elif (len(new_hastag < 2)):
                print("Hastag không được bé hơn 2 ký tự!!!")
            else:
                print("Hastag hợp lệ!!!")
                list_hastag = list_hastag + new_hastag
                print(f"Danh sách hastag mới: {list_hastag}")
        case "4":
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập vào từ khóa cần thay thế")
            count_word = description.count(find_word.lower())
            if (count_word > 0):
                description = description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế là: {description}")
            print(f"Số lượng từ tìm được là: {count_word}")
        case "5":
            print("Thoát!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")


