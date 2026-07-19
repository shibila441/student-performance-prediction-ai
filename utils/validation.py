def validate_student_input(
    study_hours,
    attendance_percentage,
    previous_marks,
    assignment_completion
):
    if study_hours < 0:
        return "Study hour cannot be negative."

    if attendance_percentage < 0 or attendance_percentage > 100:
        return "Attendance percentage must be between 0 and 100."

    if previous_marks < 0 or previous_marks > 100:
        return "Previous marks must be between 0 and 100."

    if assignment_completion not in [0, 1]:
        return "Assignment completion must be either 0 or 1."

    return None