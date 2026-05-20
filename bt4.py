while True:
    user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    quantity = int(user_input)
    if quantity > 0:
        print("Ghi nhận thành công")
        break
    else:
        print("Lỗi: Số lượng phải lớn hơn 0. Vui lòng nhập lại!")