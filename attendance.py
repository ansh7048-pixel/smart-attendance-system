"""Academic practice project: smart attendance starter.
Face-recognition pipeline is sketched; matching uses sample data.
"""
from datetime import date

students = {"S101": "Aarav", "S102": "Meera", "S103": "Rohan"}
attendance = []

def mark_present(student_id):
    if student_id not in students:
        return "Unknown student - check enrolment"
    record = (str(date.today()), student_id, students[student_id], "present")
    if record not in attendance:
        attendance.append(record)
    return record

if __name__ == "__main__":
    # In the full version, OpenCV detects a face and returns student_id.
    for sid in ["S101", "S103", "S999"]:
        print(mark_present(sid))
    print("Today:", attendance)
