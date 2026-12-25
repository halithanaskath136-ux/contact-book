# Contact Book (Python)

A menu-driven contact book that stores contacts in a local JSON file.

## Features
- Add, list, search, edit, and delete contacts
- Search by part of a contact's name (case-insensitive)
- Saves contacts in `contacts.json`, so data remains after restarting
- Starts with an empty contact list if the JSON file is missing or invalid
- Uses contact IDs so contacts with the same name can be managed separately

## Requirements
- Python 3.8 or newer
- No external packages are required

## How to run (Windows)
1. Extract this folder.
2. Open the folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:

   ```powershell
   py contact_book.py
   ```

5. Select an option from the menu.

## Data file
The program creates `contacts.json` automatically when the first contact is added.
Keep this file in the same folder as `contact_book.py`. It contains your saved contacts.

## Quick test checklist
- Add a contact and choose **List contacts**.
- Close the program and run it again; confirm the contact is still present.
- Search using only part of the person's name.
- Edit a contact using its ID.
- Delete a contact using its ID and confirm the deletion.
- Run the program when `contacts.json` does not exist; it should open with an empty list.

## GitHub submission
Create a **Public** repository named `contact-book`.
Upload `contact_book.py` and `README.md` (and optionally a sample `contacts.json` only if it contains dummy data).
Do not upload real personal contact details.

Suggested repository description:
`A menu-driven Python contact book with JSON file storage and CRUD operations.`
