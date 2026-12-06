from email_validator import EmailNotValidError, validate_email 
from store_data import add_contact
# Taking user input for contact details

# varibales I need
# full name
# Phone number
# email address
# city

def email_validator(email) -> str:
    result = validate_email(email.strip(), check_deliverability=False)
    return result.normalized


def get_contact_details():
    full_name = input("Enter full name: ")
    phone_number = input("Enter phone number: ")
    email_address = input("Enter email address: ")
    city = input("Enter city: ")

    if not phone_number.isdigit():
        print("Phone number is not valid")
        return None

    try:
        normalized_email = email_validator(email_address)
    except EmailNotValidError as exc:
        print(f"Email error {exc}")
        return None

    contact = {
        "FullName": full_name,
        "PhoneNumber": str(phone_number),
        "EmailAddress": normalized_email,
        "City": city
    }

    add_contact([contact])


    
    


