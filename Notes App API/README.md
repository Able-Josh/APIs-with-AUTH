# Notes App API

This is a simple Notes API built with FastAPI. It allows users to create, read, update, and delete notes, with each note containing a title and body. Notes are stored in a JSON file (`notes.json`), and each note also has a corresponding text file for its content.

## Features
- **Create Note:** Add a new note with a title and body.
- **Get Note:** Retrieve a note by its title.
- **Update Note:** Update the body of an existing note.
- **Delete Note:** Remove a note by its title.

## Endpoints
- `POST /notes` — Create a new note.
- `GET /notes/{title}` — Get a note by title.
- `POST /notes/{title}` — Update a note's body by title.
- `DELETE /notes/{title}` — Delete a note by title.

## Requirements
- Python 3.7+
- FastAPI
- pydantic


## File Structure
- `NotesAPI.py` — Main API code
- `notes.json` — Stores all notes
- `<title>.txt` — Individual note files


