Job Application Tracker API
A simple FastAPI-based service to manage and search job applications.

Features
Add new job applications (POST /applications)
List all job applications (GET /applications)
Search applications by status (GET /applications/search?status=pending)
Data is persisted in applications.json
Input validation and error handling.
Files
ApplicationAPI.py: Main API implementation using FastAPI and Pydantic.
file_handler.py: Handles loading and saving applications to applications.json.
applications.json: Stores job application data.