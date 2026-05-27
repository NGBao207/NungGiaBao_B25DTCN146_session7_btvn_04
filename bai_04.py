print("=== HỆ THỐNG ĐĂNG KÍ KHÓA HỌC ===")
print(" ")

number_of_forms = int(input("Nhập số lượng phiếu đăng kí: "))

if number_of_forms <= 0 :
    print("Số lượng không hợp lệ!")
    
else:
    print("\nVui lòng nhập thông tin theo định dạng:")
    print("Họ tên học viên | Tên khóa học | Mã học viên | Email")

    for i in range (number_of_forms):
        print("\nPhiếu đăng kí thứ",i +1 )
        
        registration = input("Nhập thông tin: ")

        data = registration.split("|")

        if len(data) != 4:
            print("Dữ liệu đăng kí không hợp lệ! Bỏ qua phiếu này")
            continue

        full_name = data[0].strip().title()
        course_name = data[1].strip().title()
        student_id = data[2].strip().upper()
        email = data[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ! Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ! Bỏ qua phiếu này")
            continue
        
        confirmation_code = f"{student_id}_{course_name.upper()}"

        print("\n=== PHIẾU ĐĂNG KÍ ĐÃ CHUẨN HÓA ===")
        print("Học viên: ",full_name)
        print("Khóa học: ",course_name)
        print("Mã học viên: ",student_id)
        print("Email: ",email)
        print("Mã xác nhận: ",confirmation_code)