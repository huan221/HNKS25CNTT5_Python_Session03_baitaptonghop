while True:

    n = int(input("Nhập số lượng nhân viên: "))

    for i in range(n):
        print(f"\nNhân viên thứ {i+1}:")
        ten = input("Nhập tên nhân viên: ")
        ngay_cong = int(input("Nhập số ngày đi làm: "))

        print("\n--- Thông tin nhân viên ---")
        print("Tên:", ten)
        print("Số ngày đi làm:", ngay_cong)

        if ngay_cong < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    tiep_tuc = input("\nBạn có muốn tiếp tục không? (y/n): ")

    if tiep_tuc.lower() == 'n':
        print("Chương trình kết thúc.")
        break