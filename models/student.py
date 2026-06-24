class Student():
    def __init__(self, id, name, theory_score: float, practice_score: float, assignment_score: float):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        self.average_score = 0
        self.academic_type = ""

        self.calculate_average()
        self.classify_academic()
    
    def calculate_average(self):
        self.average_score = (self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score * 0.2)

    def classify_academic(self):
        if self.average_score < 5.0:
            self.academic_type = "Yếu"

        elif self.average_score < 6.5:
            self.academic_type = "Trung bình"

        elif self.average_score < 8:
            self.academic_type = "Khá"

        else:
            self.academic_type = "Giỏi"