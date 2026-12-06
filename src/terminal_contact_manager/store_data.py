from pathlib import Path
import csv

headers = ["FullName", "PhoneNumber", "EmailAddress", "City"]


def add_contact(contact):
    needs_header = not Path("./contacts.csv").exists() or Path("./contacts.csv").stat().st_size == 0
    
    with open("./contacts.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        if needs_header:
            writer.writeheader()
        writer.writerows(contact)

        
