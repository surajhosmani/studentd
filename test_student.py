from student import Student

# -------- GRADE S TEST CASES --------
def test_grade_S_lower_boundary():
    student = Student("Test", "Test", 1, [90, 90, 90])
    assert student.assign_grade() == "S"

def test_grade_S_middle_value():
    student = Student("Test", "Test", 1, [95, 95, 95])
    assert student.assign_grade() == "S"

def test_grade_S_upper_boundary():
    student = Student("Test", "Test", 1, [100, 100, 100])
    assert student.assign_grade() == "S"


# -------- GRADE A TEST CASES --------
def test_grade_A_lower_boundary():
    student = Student("Test", "Test", 1, [80, 80, 80])
    assert student.assign_grade() == "A"

def test_grade_A_middle_value():
    student = Student("Test", "Test", 1, [85, 85, 85])
    assert student.assign_grade() == "A"

def test_grade_A_upper_boundary():
    student = Student("Test", "Test", 1, [89.99, 89.99, 89.99])
    assert student.assign_grade() == "A"


# -------- GRADE B TEST CASES --------
def test_grade_B_lower_boundary():
    student = Student("Test", "Test", 1, [65, 65, 65])
    assert student.assign_grade() == "B"

def test_grade_B_middle_value():
    student = Student("Test", "Test", 1, [70, 70, 70])
    assert student.assign_grade() == "B"

def test_grade_B_upper_boundary():
    student = Student("Test", "Test", 1, [79.99, 79.99, 79.99])
    assert student.assign_grade() == "B"


# -------- GRADE C TEST CASES --------
def test_grade_C_lower_boundary():
    student = Student("Test", "Test", 1, [50, 50, 50])
    assert student.assign_grade() == "C"

def test_grade_C_middle_value():
    student = Student("Test", "Test", 1, [55, 55, 55])
    assert student.assign_grade() == "C"

def test_grade_C_upper_boundary():
    student = Student("Test", "Test", 1, [64.99, 64.99, 64.99])
    assert student.assign_grade() == "C"


# -------- GRADE D TEST CASES --------
def test_grade_D_lower_boundary():
    student = Student("Test", "Test", 1, [40, 40, 40])
    assert student.assign_grade() == "D"

def test_grade_D_middle_value():
    student = Student("Test", "Test", 1, [45, 45, 45])
    assert student.assign_grade() == "D"

def test_grade_D_upper_boundary():
    student = Student("Test", "Test", 1, [49.99, 49.99, 49.99])
    assert student.assign_grade() == "D"


# -------- GRADE F TEST CASE --------
def test_grade_F_below_40():
    student = Student("Test", "Test", 1, [30, 35, 39])
    assert student.assign_grade() == "F"
