import os
from flask import Blueprint, render_template, request, redirect, url_for, send_file
from services.prediction_service import predict_student_score
from utils.validation import validate_student_input
from services.history_service import (
    save_prediction,
    load_prediction_history,
    clear_prediction_history,
    rewrite_prediction_history,
    calculate_summary
)

prediction_bp = Blueprint("prediction", __name__)


@prediction_bp.route("/", methods=["GET", "POST"])
def home():
    print("Method:",request.method)

    # Load all previously saved prediction history
    history = load_prediction_history()

    search=request.args.get("search","")
    filtered_history=[]

    for item in history:
        row=" ".join(item).lower()

        if search.lower() in row:
           filtered_history.append(item)
           
    summary = calculate_summary(history)

    if request.method == "POST":

        study_hours = float(request.form["study_hours"])
        attendance_percentage = float(request.form["attendance_percentage"])
        previous_marks = float(request.form["previous_marks"])

        assignment_completion = request.form["assignment_completion"]

        if assignment_completion == "yes":
            assignment_completion = 1
        else:
            assignment_completion = 0

        error = validate_student_input(
            study_hours,
            attendance_percentage,
            previous_marks,
            assignment_completion
        )

        if error:
            return render_template(
                "index.html",
                error=error,
                study_hours=study_hours,
                attendance_percentage=attendance_percentage,
                previous_marks=previous_marks,
                assignment_completion=assignment_completion,
                history=history,
                filtered_history=filtered_history,
                search=search,
                summary=summary
            )

        prediction, performance = predict_student_score(
            study_hours,
            attendance_percentage,
            previous_marks,
            assignment_completion
        )

        save_prediction(
            study_hours,
            attendance_percentage,
            previous_marks,
            assignment_completion,
            prediction,
            performance
        )

        history = load_prediction_history()
        
        filtered_history=[]

        for item in history:
            row = " ".join(item).lower()

            if search.lower() in row:
              filtered_history.append(item)

        
            
        summary = calculate_summary(history)

        return render_template(
            "index.html",
            prediction=prediction,
            performance=performance,
            study_hours=study_hours,
            attendance_percentage=attendance_percentage,
            previous_marks=previous_marks,
            assignment_completion=assignment_completion,
            history=history,
            filtered_history=filtered_history,
            search=search,
            summary=summary
        )

    # Show the page for GET requests
    return render_template(
        "index.html",
        history=history,
        filtered_history=filtered_history,
        search=search,
        summary=summary
    )

@prediction_bp.route("/clear_history", methods=["POST"])
def clear_history():

    clear_prediction_history()

    return redirect(url_for("prediction.home"))


@prediction_bp.route("/export_history", methods=["GET"])
def export_prediction_history():

    file_path = "dataset/prediction_history.csv"

    # Check whether the history file exists.
    if not os.path.exists(file_path):
        return redirect(url_for("prediction.home"))

    # Download the prediction history CSV file.
    return send_file(
        file_path,
        as_attachment=True
    )


@prediction_bp.route("/delete_prediction", methods=["POST"])
def delete_prediction():

    # Get the prediction details from the form.
    date = request.form["date"]
    time = request.form["time"]
    search = request.form["search"]

    # Load the prediction history.
    history = load_prediction_history()

    # Find and delete the selected prediction.
    for index, item in enumerate(history):
        if item[0] == date and item[1] == time:
            history.pop(index)
            break

    # Rewrite the CSV file with the updated history.
    rewrite_prediction_history(history)

    # Return to the home page while keeping the search text.
    return redirect(url_for("prediction.home", search=search))