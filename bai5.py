'''
1. Phân tích Input / Output
a) Dữ liệu đầu vào (Input)

Chương trình yêu cầu người dùng nhập các dữ liệu sau:

Lựa chọn chức năng trong menu (menu_choice)
Số lượng chi nhánh (branch_count)
Số lớp học của từng chi nhánh (class_count)
Số học viên của từng lớp (student_count)

Tất cả dữ liệu đều có kiểu số nguyên (int).

Ngoài ra, chương trình yêu cầu:

số chi nhánh phải lớn hơn 0
số lớp phải lớn hơn 0
số học viên không được âm.

Nếu người dùng nhập sai kiểu dữ liệu hoặc nhập dữ liệu không hợp lệ thì chương trình sẽ yêu cầu nhập lại.

b) Dữ liệu đầu ra (Output)

Chương trình sẽ hiển thị:

Menu chức năng
Tổng số học viên của từng chi nhánh
Các lớp có dưới 10 học viên
Chi nhánh có nhiều học viên nhất
Hướng dẫn sử dụng chương trình
Thông báo lỗi nếu dữ liệu nhập không hợp lệ.
2. Đề xuất giải pháp

Chương trình sử dụng kết hợp:

vòng lặp while
vòng lặp for
câu lệnh điều kiện if
cấu trúc xử lý lỗi try-except.
a) Sử dụng vòng lặp
Vòng lặp while True

Được dùng để:

hiển thị menu liên tục
yêu cầu nhập lại khi dữ liệu sai
giúp chương trình chạy cho đến khi người dùng chọn thoát.
Vòng lặp for

Được dùng để:

duyệt qua từng chi nhánh
duyệt qua từng lớp học của mỗi chi nhánh.
b) Kiểm tra dữ liệu hợp lệ

Chương trình sử dụng:

try:
except ValueError:

để tránh lỗi khi người dùng nhập chữ thay vì số.

Ngoài ra còn kiểm tra:

số chi nhánh phải lớn hơn 0
số lớp phải lớn hơn 0
số học viên không được nhỏ hơn 0.

Nếu dữ liệu không hợp lệ:

chương trình sẽ hiển thị thông báo lỗi
yêu cầu người dùng nhập lại.
c) Các bước thực hiện chương trình
Bước 1: Hiển thị menu

Chương trình hiển thị các chức năng:

Nhập dữ liệu và xem báo cáo
Hướng dẫn sử dụng
Thoát chương trình
Bước 2: Người dùng chọn chức năng
Nếu chọn 1 → nhập dữ liệu và thống kê
Nếu chọn 2 → hiển thị hướng dẫn
Nếu chọn 3 → kết thúc chương trình
Nếu nhập sai → thông báo lỗi.
Bước 3: Nhập số lượng chi nhánh

Chương trình yêu cầu nhập số lượng chi nhánh và kiểm tra dữ liệu hợp lệ.

Bước 4: Nhập số lớp của từng chi nhánh

Sử dụng vòng lặp for để xử lý từng chi nhánh.

Mỗi chi nhánh:

nhập số lớp học
kiểm tra dữ liệu hợp lệ.
Bước 5: Nhập số học viên từng lớp

Tiếp tục dùng vòng lặp for để nhập số học viên của từng lớp.

Chương trình sẽ:

tính tổng học viên của chi nhánh
kiểm tra lớp dưới 10 học viên.
Bước 6: Thống kê và hiển thị báo cáo

Sau khi nhập xong:

hiển thị tổng học viên từng chi nhánh
tìm chi nhánh có nhiều học viên nhất
kiểm tra có lớp dưới 10 học viên hay không.
'''





while True:
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    try:
        menu_choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("Vui lòng nhập số nguyên!")
        continue

    if menu_choice == 1:

        while True:
            try:
                branch_count = int(input("Nhập số lượng chi nhánh: "))

                if branch_count <= 0:
                    print("Số chi nhánh phải lớn hơn 0!")
                    continue

                break

            except ValueError:
                print("Vui lòng nhập số nguyên!")

        max_students = 0
        max_branch = 0
        has_low_class = False

        for branch_index in range(1, branch_count + 1):

            print(f"\n--- Chi nhánh {branch_index} ---")

            while True:
                try:
                    class_count = int(input("Nhập số lớp học: "))

                    if class_count <= 0:
                        print("Số lớp phải lớn hơn 0!")
                        continue

                    break

                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            total_students = 0

            for class_index in range(1, class_count + 1):

                while True:
                    try:
                        student_count = int(
                            input(f"Nhập số học viên lớp {class_index}: ")
                        )

                        if student_count < 0:
                            print("Số học viên không được âm!")
                            continue

                        break

                    except ValueError:
                        print("Vui lòng nhập số nguyên!")

                total_students += student_count

                if student_count < 10:
                    has_low_class = True
                    print(
                        f"Lớp dưới 10 học viên: "
                        f"Chi nhánh {branch_index} - Lớp {class_index}"
                    )

            print(f"Tổng học viên chi nhánh {branch_index}: {total_students}")

            if total_students > max_students:
                max_students = total_students
                max_branch = branch_index

        print("\n========== BÁO CÁO ==========")

        print(
            f"Chi nhánh có nhiều học viên nhất: "
            f"Chi nhánh {max_branch} "
            f"({max_students} học viên)"
        )

        if has_low_class == False:
            print("Không có lớp nào dưới 10 học viên.")

    elif menu_choice == 2:

        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("1. Chọn chức năng từ menu.")
        print("2. Nhập số lượng chi nhánh.")
        print("3. Nhập số lớp của từng chi nhánh.")
        print("4. Nhập số học viên từng lớp.")
        print("5. Hệ thống sẽ thống kê tự động.")
        print("6. Số học viên không được âm.")

    elif menu_choice == 3:

        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 3.")