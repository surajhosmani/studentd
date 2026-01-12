

class Student:
    def __init__(self, name, department, semester, marks):
        self.name = name
        self.department = department
        self.semester = semester
        self.marks = marks

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def assign_grade(self):
        avg = self.calculate_average()
        if 90 <= avg <= 100:
            return "S"
        elif 80 <= avg < 90:
            return "A"
        elif 65 <= avg < 80:
            return "B"
        elif 50 <= avg < 65:
            return "C"
        elif 40 <= avg < 50:
            return "D"
        else:
            return "F"

    def display_report(self):
        print("---- Student Report ----")
        print(f"Name       : {self.name}")
        print(f"Department : {self.department}")
        print(f"Semester   : {self.semester}")
        print(f"Marks      : {self.marks}")
        print(f"Average    : {self.calculate_average():.2f}")
        print(f"Grade      : {self.assign_grade()}")


def main():
    # Predefined student data (CI/CD friendly)
    student = Student(
        name="suraj hosamani",
        department="bca",
        semester=3,
        marks=[85, 78, 92]
    )

    student.display_report()


if __name__ == "__main__":
    main()
