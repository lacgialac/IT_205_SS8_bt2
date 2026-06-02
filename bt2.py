while True:
    print("\n--------Menu -------")
    print("1.  Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản Shop")
    print("3. Kiểm tra ma giam gia hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")   
    print("5. Thoát")
    choice = input("Chọn: ")
    if not choice.isdigit() or int(choice) not in [1,2,3,4,5]:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
        continue
    elif choice == 1:
        name= input("tên TK ng đăng video: ")
        title = input("tiêu đề video: ")
        description = input("mô tả video: ")
        hashtags = input("hashtag cách nhau bởi dấu phẩy: ")

        name = name.strip()
        title= title.strip().title()
        description = description.strip()
        total_length_des = len(description)
        hashtags_list  = hashtags.strip()
        description = description.lower()
        description=description.upper()

        print("\nBáo cáo thống kê:")
        print(f"Tên tài khoản: {name}")
        print(f"Tiêu đề video: {title}")
        print(f"Mô tả video: {description}")
        print(f"Độ dài mô tả: {total_length_des} ký tự")
        print(f"Hashtags: {hashtags_list}")
        print(f"Hashtags: {description.lower()}")
        print(f"Hashtags: {description.upper()}")
    elif choice == 2 :
        name= input("Nhập tên tài khoản Shop: ")
        name =  name.strip().lower()
        if not name.startswith("-shop"):
            name = "-shop" + name

        name= name.replace(" ", "_")
        print(f"Tên tài khoản Shop đã chuẩn hóa: {name}")
    elif choice == 3:
        code = input("nhap vao 1 ma giam gia: ")
        if code == "" or (len(code) >6 and len(code)<12) or code == None:
            print("Mã giảm giá không hợp lệ. Vui lòng nhập lại.")
        else:     
            if not name.isupper() and not name.isdigit() and not name.isalpha() and name.startswith("Sale") : 
                print("Mã giảm giá hợp lệ.")
            else :
                print("Mã giảm giá phải là chữ cái in hoa hoặc số và không chứa ký tự đặc biệt.")
    elif choice == 4:
        key = input("Nhập từ khóa cần tìm kiếm: ")
        replacement = input("Nhập từ khóa thay thế: ")

        if 'description' not in locals():
            print("Vui lòng nhập dữ liệu video trước khi thực hiện tìm kiếm và thay thế.")
        else:
            updated_description = description.replace(key, replacement)
            print(f"Mô tả sau khi thay thế: {updated_description}")

    elif choice == 5:
        print("Thoát chương trình.")
        break