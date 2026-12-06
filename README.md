# Terminal Contact Manager

Project: Contact Book (CLI) with JSON storage

Build a terminal app where you can add, search, edit, and delete contacts (name, phone, email), and the data persists between runs.

## Why this is the right next step:

Your expense tracker only writes data. It never reads it back. This project forces you to do the full cycle (create, read, update, delete), which is the foundation of almost every real application, including the backend work you'll do later with Java.

## What it will teach you:

- Functions as the main structure. Right now your code is one long script. Here, you'd write add_contact(), search_contact(), delete_contact(), and so on, with a main() that shows a menu.
- Loading data on startup. Use the json module to save and load a list of dictionaries, so contacts survive after closing the program.
- Error handling. try/except for a missing file, a corrupted JSON file, or invalid menu input. Your tracker would crash if someone typed letters for the expense amount.
- Input validation. Rejecting empty names, checking that the phone number has only digits, and preventing duplicates.
- Searching and updating. Looping through dictionaries, partial matching ("ali" in name.lower()), and modifying records in place.

## Suggested build order:

- enu loop with options: Add, View all, Search, Edit, Delete, Exit
- Save to and load from contacts.json
- Add validation and try/except
- Optional stretch: sort contacts alphabetically, or export to CSV using what you already know

Rule for yourself: since you used AI for the last one, try writing the first working version completely on your own, even if it's ugly. Only then ask for help improving it. Getting stuck and debugging your own mess is where most of the learning happens.