student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

# case 1
def  display_grades(avg_score):
    if avg_score >= 8:
        return 'Giỏi'
    elif 6.5 <= avg_score <8:
        return 'Khá'
    elif 5 <= avg_score < 6.5:
        return 'Trung bình'
    else:
        return 'Yếu'


def display_students(student_list):
    if student_list == []:
        print("Danh sách học viên hiện đang trống!")
    else:
        print("-------------- DANH SÁCH SINH VIÊN --------------")

        for index, value in enumerate(student_list, start=1):
            avg_score = (value['math'] + value['physics'] + value['chemistry']) / 3
            rank = display_grades(avg_score)
            print(f"{index}. [{value['student_id']}] {value['name']:<15} | Toán: {value['math']:<5} | Lý: {value['physics']:<5} | Hóa: {value['chemistry']:<5} | ĐTB: {avg_score:.3} - {rank}")



# case 2
def validate_score(subject_name):
    score = input(f"Nhập điểm {subject_name} (0-10): ").strip()
    while float(score) < 0 or float(score) > 10:
        score = input(f"Điểm {subject_name} nhập không hợp lệ! Vui lòng nhập lại (0-10): ")
    score = float(score)
    
    return score



def update_student_score(student_records):
    student_id = input("Nhập MÃ sinh viên cần UPDATE: ").strip().upper()
    found = False

    for student in student_records:
        if student['student_id'] == student_id:
            found = True
            while True:
                choose = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa):")
                match choose:
                    case '1':
                        student['math'] = validate_score("Toán")
                        print("Cập nhật điểm Toán thành công!")
                    case '2':
                        student['physics'] = validate_score("Lý")
                        print("Cập nhật điểm Lý thành công!")
                    case '3':
                        student['chemistry'] = validate_score("Hóa")
                        print("Cập nhật điểm Hóa thành công!")
                    case '0':
                        print("Thoát MENU UPDATE... ")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ! Vui lòng chọn (1-3): ")

                break
    if not found:
        print("Không tìm thấy MÃ bạn vừa nhập!")
    


# case 3
def generate_report(student_records):
    count = 0
    count_lose = 0
    for index, value in enumerate(student_records, start=1):
        avg_score = (value['math'] + value['physics'] + value['chemistry']) / 3
        if avg_score >= 5:
            count += 1
        else:
            count_lose += 1
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {len(student_records)}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {count} sinh viên (chiếm {(count/len(student_records))*100:.4}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {count_lose} sinh viên (chiếm {(count_lose/len(student_records))*100:.4}%)")
    print("-"*50)


# case 4
def find_valedictorian(student_records):
    max_avg_score = 0
    for value in student_records:
        avg_score = (value['math'] + value['physics'] + value['chemistry']) / 3
        if avg_score > max_avg_score:
            max_avg_score = avg_score

    for value in student_records:
        avg_score = (value['math'] + value['physics'] + value['chemistry']) / 3
        if avg_score == max_avg_score:
            print("--- VINH DANH THỦ KHOA ---")
            print(f"Sinh viên: {value['name']} (Mã: {value['student_id']})")
            print(f"Điểm Trung Bình: {max_avg_score:.3}")
            print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
            print("-"*50)
            break

while True:
    choice = input("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
        1. Xem bảng điểm và học lực
        2. Cập nhật điểm thi sinh viên
        3. Báo cáo thống kê (Đỗ/Trượt)
        4. Tìm sinh viên Thủ khoa
        5. Thoát chương trình
        ======================================================
        Chọn chức năng (1-5):""")
    
    match choice:
        case "1":
            display_students(student_records)
        case "2":
            update_student_score(student_records)
            
        case "3":
            generate_report(student_records)
        case "4":
            find_valedictorian(student_records)
        case "5":
            print("Thoát chương trình...")
            break
        case _:
            print("Lựa chọn của bạn không hợp lệ! Vui lòng nhập (1-5): ")