from email_validator import EmailNotValidError, validate_email 
# Taking user input for contact details

# varibales I need
# full name
# Phone number
# email address
# city

def email_validator(email) -> str:
    return validate_email(email, check_deliverability=False)

def get_contact_details():
    full_name = input("Enter full name: ")
    phone_number = input("Enter phone number: ")
    email_address = input("Enter email address: ")
    city = input("Enter city: ")

    if email_validator(email_address) and phone_number.isdigit():
        return {
            "FullName": full_name,
            "PhoneNumber": str(phone_number),
            "EmailAddress": email_address,
            "City": city
        }
    else :
        return "Please enter valid email or phone number"
    


