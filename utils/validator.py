def validate_student_id(student_id_raw, students):
    if not student_id_raw:
        raise ValueError("Mã sinh viên không được rỗng!")
    
    is_exist = any(s for s in students if s.id.lower() == student_id_raw.lower())
    if is_exist:
        raise ValueError("Mã sinh viên đã tồn tại!")
    

def validate_student_name(student_name_raw):
    if not student_name_raw:
        raise ValueError("Tên sinh viên không được rỗng!")


def validate_theory_score(theory_score_str):
    try:
        theory_score = float(theory_score_str)

    except ValueError:
        raise ValueError("Điểm lý thuyết không hợp lệ!")
    
    if not 0.0 <= theory_score <= 10.0:
        raise ValueError("Điểm lý thuyết vượt quá giới hạn điểm! (Từ 0 đến 10)")
    
    return theory_score
    

def validate_practice_score(practice_score_raw):
    try:
        practice_score = float(practice_score_raw)
    except ValueError:
        raise ValueError("Điểm lý thuyết không hợp lệ!")
    
    if not 0.0 <= practice_score <= 10.0:
        raise ValueError("Điểm lý thuyết vượt quá giới hạn điểm! (Từ 0 đến 10)")
    
    return practice_score

def validate_assignment_score(assignment_score_str):
    try:
        assignment_score = float(assignment_score_str)
    except ValueError:
        raise ValueError("Điểm lý thuyết không hợp lệ!")
    
    if not 0.0 <= assignment_score <= 10.0:
        raise ValueError("Điểm lý thuyết vượt quá giới hạn điểm! (Từ 0 đến 10)")

    return assignment_score
