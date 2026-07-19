
import os
from datetime import datetime


def save_prediction(
    study_hours,
    attendance_percentage,
    previous_marks,
    assignment_completion,
    prediction,
    performance
):
    timestamp = datetime.now().strftime("%d %B %Y, %I:%M %p")

    with open("dataset/prediction_history.csv", "a", encoding="utf-8") as file:

        # If the CSV file is empty, write the header row first.
        if os.path.getsize("dataset/prediction_history.csv") == 0:
            file.write(
                "Timestamp,Study Hours,Attendance Percentage,"
                "Previous Marks,Assignment Completion,"
                "Prediction,Performance\n"
            )

        row = (
            f"{timestamp},"
            f"{study_hours},"
            f"{attendance_percentage},"
            f"{previous_marks},"
            f"{assignment_completion},"
            f"{prediction},"
            f"{performance}\n"
        )

        file.write(row)


def load_prediction_history():
    history = []

    try:
        with open("dataset/prediction_history.csv", "r", encoding="utf-8") as file:

            # If the file is empty, return an empty list.
            if os.path.getsize("dataset/prediction_history.csv") == 0:
                return []

            # Skip the header row.
            next(file)

            # Read each line from the CSV file.
            for line in file:

                # Remove the newline character and split the line into a list.
                data = line.strip().split(",")

                # Add the data to the history list.
                history.append(data)

    except FileNotFoundError:
        return []

    return history


def clear_prediction_history():

    with open("dataset/prediction_history.csv", "w", encoding="utf-8") as file:
        file.write(
            "Timestamp,Study Hours,Attendance Percentage,"
            "Previous Marks,Assignment Completion,"
            "Prediction,Performance\n"
        )


def rewrite_prediction_history(history):

    with open("dataset/prediction_history.csv", "w", encoding="utf-8") as file:

        # Write the CSV header.
        file.write(
            "Timestamp,Study Hours,Attendance Percentage,"
            "Previous Marks,Assignment Completion,"
            "Prediction,Performance\n"
        )

        # Write every prediction back into the CSV file.
        for item in history:

            row = ",".join(item)

            file.write(row + "\n")

            
def calculate_summary(history):

    summary = {}

    summary["total_predictions"] = len(history)

    total_score = 0

    excellent_count = 0
    good_count = 0
    needs_improvement_count = 0

    if len(history) > 0:
        highest_mark = float(history[0][6])
        lowest_mark = float(history[0][6])
    else:
        highest_mark = 0
        lowest_mark = 0

    for item in history:

        current_score = float(item[6])

        total_score += current_score

        if current_score > highest_mark:
            highest_mark = current_score

        if current_score < lowest_mark:
            lowest_mark = current_score

        if item[7] == "Excellent":
            excellent_count += 1

        elif item[7] == "Good":
            good_count += 1

        else:
            needs_improvement_count += 1

    if len(history) > 0:
        average_score = total_score / len(history)
    else:
        average_score = 0

    summary["average_score"] = round(average_score, 2)
    summary["excellent_count"] = excellent_count
    summary["good_count"] = good_count
    summary["needs_improvement_count"] = needs_improvement_count
    summary["highest_mark"] = highest_mark
    summary["lowest_mark"] = lowest_mark

    return summary
