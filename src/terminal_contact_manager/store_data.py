from pathlib import Path
import csv
from input import get_contact_details

contacts = []

contact = get_contact_details()
contacts.append(contact)

headers = ["FullName", "PhoneNumber", "EmailAddress", "City"]

needs_header = not Path("./contacts.csv").exists() or Path("./contacts.csv").stat().st_size == 0

def add_contact(contact):
    with open("./contacts.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        if needs_header:
            writer.writeheader()
        writer.writerows(contact)

        
add_contact(contacts)
