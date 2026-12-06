# Searching contacts
import csv

# user can search via 
# 1. name
# 2. city
# 3. phone number
# 4. email


def search_option() -> str:
    headers = ["FullName", "PhoneNumber", "EmailAddress", "City"]
    print("""Choose one option to search the contact database
1. Name
2. Phone Number
3. Email Address
4. City
""")
    search_option = int(input(">>"))
    return str(headers[search_option-1])


def search_contact():
    search_column = search_option()
    search_text = input("Enter your search text: ").strip().lower()

    with open("./contacts.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        matches = [
            row for row in reader
            if search_text in (row.get(search_column) or "").strip().lower()
        ]
        
        return matches


