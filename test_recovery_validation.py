
import pytest
from recovery import restore_student


@pytest.mark.parametrize(
    "student_id",
    [-999, -1, 0, "abc", None, True, 1.5]
)
def test_invalid_student_id(student_id):
    with pytest.raises(
        ValueError,
        match="Student ID must be a positive integer"
    ):
        restore_student(student_id)

