from models.student_manager import StudentManager

def main():
    student_manager = StudentManager()

    while True:
        print("===================== MENU =====================")
        print("     1. Hiển thị danh sách sinh viên")
        print("     2. Thêm sinh viên mới")
        print("     3. Cập nhật điểm sinh viên")
        print("     4. Xóa sinh viên")
        print("     5. Tìm kiếm sinh viên")
        print("     6. Thoát")
        print("=================================================")

        user_choice = input("Nhập lựa chọn của bạn: ")

        match user_choice:
            case "1":
                student_manager.show_all()

            case "2":
                student_manager.add_student()

            case "3":
                student_manager.update_student()

            case "4":
                student_manager.delete_student()

            case "5":
                student_manager.search_student()

            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")
                continue


if __name__ == "__main__":
    main()