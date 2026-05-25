from student_marks import check_result

def test_pass():
    assert check_result(80) == "Pass"

def test_fail():
    assert check_result(20) == "Fail"

def test_boundary():
    assert check_result(30) == "Pass"