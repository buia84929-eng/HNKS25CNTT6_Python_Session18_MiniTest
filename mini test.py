students = [
    {
        "id": "SV001",
        "student_name": "Nguyen Van A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry_score": 9.0,
        "avg_score": 8.17,
        "academic_ranking": "Giỏi"
    },
    {
        "id": "SV002",
        "student_name": "Tran Thi B",
        "math_score": 6.5,
        "physics_score": 6.0,
        "chemistry_score": 7.0,
        "avg_score": 6.50,
        "academic_ranking": "Khá"
    },
    {
        "id": "SV003",
        "student_name": "Le Van C",
        "math_score": 5.0,
        "physics_score": 5.5,
        "chemistry_score": 6.0,
        "avg_score": 5.50,
        "academic_ranking": "Trung Bình"
    }
]

def display_student(student_list):
    if len(student_list) == 0:
        print('Danh sách sinh viên hiện đang trống')
        return
    print(f'{'Mã SV':<5} | {'Họ Tên':<20} | {'Toán':<5} | {'Lý':<5} | {'Hóa':<5} | {'ĐTB':<5} | {'Xếp loại':<10}')
    print('---------------------------------------------------------------------')

    for student in student_list:
        print(f"{student['id']:<5} | {student['student_name']:<20} | {student['math_score']:<5} | {student['physics_score']:<5} | {student['chemistry_score']:<5} | {student['avg_score']:<5} | {student['academic_ranking']:<5}")

def check_id(student_list, student_id):
    for student in student_list:
        if student["id"] == student_id:
            return True
    return False

def add_student(student_list):
    print('Thông tin cơ bản của sinh viên')
    new_id = input('Nhập mã SV: ').strip()
    if new_id == "":
        print('Mã SV không được để trống')
        return 
    if  check_id(student_list, new_id):
        print('Mã SV đã tồn tại')
        return
    
    new_name = input('Nhập tên SV: ').strip()
    if new_name == "":
        print('Tên SV không được để trống')
        return
    
    math_new = float(input('Nhập điểm toán: '))
    physics_new = float(input('Nhập điểm Lý: '))
    chemistry_new = float(input('Nhập điểm Hóa: '))

    avg_score = round((math_new + physics_new + chemistry_new) / 3,2)

    if avg_score < 5:
        academic_ranking = "Yếu"
    elif avg_score < 7:
        academic_ranking = "Trung Bình"
    elif avg_score < 8:
        academic_ranking = "Khá"
    else:
        academic_ranking = "Giỏi"

    new_student = {
        "id": new_id,
        "student_name": new_name,
        "math_score": math_new,
        "physics_score": physics_new,
        "chemistry_score": chemistry_new,
        "avg_score": avg_score,
        "academic_ranking": academic_ranking
    }
    student_list.append(new_student)
    print("Thêm sinh viên thành công!")

def update_student(student_list):
    print('Cập nhật thông tin SV')
    student_id = input('Nhập mã SV cần cập nhật: ').strip()
    for student in student_list:
        if student["id"] == student_id:
            math_new = float(input('Nhập điểm Toán mới: '))
            physics_new = float(input('Nhập điểm Lý mới: '))
            chemistry_new = float(input('Nhập điểm Hóa mới: '))

            avg_score = round((math_new + physics_new + chemistry_new) / 3,2)

            if avg_score < 5:
                academic_ranking = "Yếu"
            elif avg_score < 7:
                academic_ranking = "Trung Bình"
            elif avg_score < 8:
                academic_ranking = "Khá"
            else:
                academic_ranking = "Giỏi"

            student["math_score"] = math_new
            student["physics_score"] = physics_new
            student["chemistry_score"] = chemistry_new
            student["avg_score"] = avg_score
            student["academic_ranking"] = academic_ranking

            print("Cập nhật thành công!")
            return
    print("Không tìm thấy sinh viên!")

def delete_student(student_list):
    print('Xóa thông tin SV')
    delete_new = input('Nhập mã SV muốn xóa: ').strip().upper()
    if delete_new == "":
        print('Không được để trống mã SV')
        return
    for i,student in enumerate(student_list):
        if student["id"] == delete_new:
            students.pop(i)
            print('Xóa thông tin SV thành công')
            break

while True:
    print('''
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát
''')
    choice = int(input('Nhập lựa chọn của bạn (1-8): '))
    match choice:
        case 1:
            display_student(students)
        case 2:
            add_student(students)
        case 3:
            update_student(students)
        case 4:
            delete_student(students)
        case 8:
            print('Thoát chương trình.')
            break
        case _:
            print('Vui lòng nhập lựa chọn khác')