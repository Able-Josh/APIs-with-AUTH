# Student Result Management API

This is a simple FastAPI-based RESTful API for managing student results. It allows you to add new student records, retrieve all students, and fetch individual student results by name. Data is stored in a local JSON file (`students.json`).

## Features
- **Add Student**: Submit a student's name and subject scores. The API calculates the average and assigns a grade (Excellent, Good, Pass, Fail).
- **Get All Students**: Retrieve the list of all student records
- **Get Student by Name**: Fetch a specific student's result using their name.

## Endpoints
- `GET /students` — Returns all student records.
- `GET /students/{name}` — Returns the record for a student with the given name.
- `POST /students` — Adds a new student. Requires JSON body:
  ```json
  {
    "name": "Student Name",
    "subject_scores": [80, 90, 70]
  }
  ```


## Notes
- Student data is stored in `students.json` in the project directory.
- Grades are assigned based on the average score:
  - 70–100: Excellent
  - 50–69: Good
  - 40–49: Pass
  - 0–39: Fail

## License
This project is for educational purposes.
