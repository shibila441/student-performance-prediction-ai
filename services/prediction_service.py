import joblib

loaded_model = joblib.load("model/student_model.pkl")

def predict_student_score(
    study_hours,
    attendance_percentage,
    previous_marks,
    assignment_completion
):
    input_data = [[
        study_hours,
        attendance_percentage,
        previous_marks,
        assignment_completion
    ]]

    prediction = round(loaded_model.predict(input_data)[0], 2)

    if prediction >= 80:
        performance = "Excellent"
    elif prediction >= 60:
        performance = "Good"
    else:
        performance = "Needs Improvement"

    return prediction, performance