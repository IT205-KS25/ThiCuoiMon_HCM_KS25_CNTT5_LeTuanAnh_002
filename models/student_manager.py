from .student import Student
from utils.validator import validate_assignment_score, validate_practice_score, validate_student_id, validate_student_name, validate_theory_score


class StudentManager():
    def __init__(self):
        self.students = []


    def show_all(self):
        if not self.students:
            print("Danh sách sinh viên đang rỗng!")
            return
        
        header = f'{"Mã Sinh Viên":<12} | {"Họ tên":<20} | {"Điểm LT":^8} | {"Điểm TH":^8} | {"Điểm BT":^8} | {"Điểm TK":^8} | {"Học lực":^12}'
        print("-" * len(header))
        print(header)
        print("-" * len(header))
        for s in self.students:
            print(f'{s.id:<12} | {s.name:<20} | {s.theory_score:^8.1f} | {s.practice_score:^8.1f} | {s.assignment_score:^8.1f} | {s.average_score:^8.1f} | {s.academic_type:^12}')
        print("-" * len(header))
        return


    def add_student(self):  
        while True:
            try:
                student_id_raw = input("Nhập mã sinh viên: ").strip()
                validate_student_id(student_id_raw, self.students)
                student_id = student_id_raw.upper()
                break
            except ValueError as e:
                print(e)

        while True:
            try:
                student_name_raw = input("Nhập tên sinh viên: ").strip()
                validate_student_name(student_name_raw)
                student_name = student_name_raw.title()
                break
            except ValueError as e:
                print(e)
        
        while True:
            try:
                theory_score = validate_theory_score(input("Nhập điểm 'Lý Thuyết' của SV: ").strip())
                break
            except ValueError as e:
                print(e)

        while True:
            try: 
                practice_score = validate_practice_score(input("Nhập điểm 'Thực Hành' của SV: ").strip())
                break
            except ValueError as e:
                print(e)

        while True:
            try: 
                assignment_score = validate_assignment_score(input("Nhập điểm 'Bài Tập' của SV: ").strip())
                break
            except ValueError as e:
                print(e)   
        

        new_student = Student(student_id, student_name, theory_score, practice_score, assignment_score)
        self.students.append(new_student)
        print("Thêm sinh viên thành công!")
        return
    

    def update_student(self):
        if not self.students:
            print("Danh sách sinh viên đang rỗng! Hãy khởi tạo sinh viên mới trước khi sử dụng tính năng 'Cập nhật'.")
            return

        while True:
            student_id_raw = input("Nhập mã sinh viên: ").strip()
            
            if not student_id_raw:
                print("Mã sinh viên không được để trống!")
                continue
            else:
                break

        for s in self.students:
            if s.id.lower() == student_id_raw.lower():
                print(f"Đã tìm thấy sinh viên có mã {student_id_raw}!")

                while True:
                    try:
                        theory_score = validate_theory_score(input("Nhập điểm 'Lý Thuyết' mới của SV:").strip())
                        break
                    except ValueError as e:
                        print(e)

                while True:
                    try: 
                        practice_score = validate_practice_score(input("Nhập điểm 'Thực Hành' mới của SV: ").strip())
                        break
                    except ValueError as e:
                        print(e)

                while True:
                    try: 
                        assignment_score = validate_assignment_score(input("Nhập điểm 'Bài Tập' mới của SV: ").strip())
                        break
                    except ValueError as e:
                        print(e)  

                s.theory_score = theory_score
                s.practice_score = practice_score
                s.assignment_score = assignment_score
                
                s.calculate_average()
                s.classify_academic()

                print(f"Cập nhật điểm số thành công cho sinh viên có mã {student_id_raw}!")

                header = f'{"Mã Sinh Viên":<12} | {"Họ tên":<20} | {"Điểm LT":^8} | {"Điểm TH":^8} | {"Điểm BT":^8} | {"Điểm TK":^8} | {"Học lực":^12}'
                print("-" * len(header))
                print(header)
                print("-" * len(header))
                print(f'{s.id:<12} | {s.name:<20} | {s.theory_score:^8.1f} | {s.practice_score:^8.1f} | {s.assignment_score:^8.1f} | {s.average_score:^8.1f} | {s.academic_type:^12}')
                print("-" * len(header))

                return
        else:
            print(f"Không tìm thấy sinh viên cần cập nhật!")
            return
        

    def delete_student(self):
        if not self.students:
            print("Danh sách sinh viên đang rỗng! Hãy khởi tạo sinh viên mới trước khi sử dụng tính năng 'Xóa'.")
            return

        while True:
            student_id_raw = input("Nhập mã sinh viên: ").strip()
            
            if not student_id_raw:
                print("Mã sinh viên không được để trống!")
                continue
            else:
                break

        for s in self.students:
            if s.id.lower() == student_id_raw.lower():
                print(f"Đã tìm thấy sinh viên có mã {student_id_raw}!")
                
                while True:
                    user_confirm = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip()

                    if not user_confirm.upper() in ["Y", "N"]:
                        print("Câu trả lời không hợp lệ! Vui lòng chỉ trả lời Y hoặc N.")
                        continue

                    if user_confirm.upper() == "Y":
                        self.students.remove(s)
                        print("Xóa sinh viên thành công!")
                        return
                    else:
                        print("Đã hủy thao tác xóa!")
                        return
        else:
            print("Không tìm thấy sinh viên cần xóa!")
            return


    def search_student(self):
        if not self.students:
            print("Danh sách sinh viên đang rỗng! Hãy khởi tạo sinh viên mới trước khi sử dụng tính năng 'Tìm kiếm'.")
            return

        while True:
            keyword = input("Nhập từ khóa tìm kiếm: ").strip()

            if not keyword:
                print("Từ khóa không được rỗng!")
                continue
            else:
                break
        
        result_searching = [s for s in self.students if keyword.lower() in s.name.lower()]

        if not result_searching:
            print("Không tìm thấy sinh viên phù hợp!")
            return
        
        else:
            print(f"Tìm thấy {len(result_searching)} sinh viên!")
            print("Danh sách sinh viên đã tìm thấy:")

            header = f'{"Mã Sinh Viên":<12} | {"Họ tên":<20} | {"Điểm LT":^8} | {"Điểm TH":^8} | {"Điểm BT":^8} | {"Điểm TK":^8} | {"Học lực":^12}'
            print("-" * len(header))
            print(header)
            print("-" * len(header))
            for s in result_searching:
                print(f'{s.id:<12} | {s.name:<20} | {s.theory_score:^8.1f} | {s.practice_score:^8.1f} | {s.assignment_score:^8.1f} | {s.average_score:^8.1f} | {s.academic_type:^12}')
            print("-" * len(header))
            return

















