from input import get_contact_details
from search_contact import search_contact

def main():
    print("Welcome to Terminal Contact Manager.")

    while True:
        print("""Here are your options
    1. Add contact
    2. Search contact
    3. Exit
    """)
        choice = int(input(">> ").strip())

        if choice == 1:
            get_contact_details()
        if choice == 2:
            results = search_contact()
            if results:
                print(results)
            else:
                print("No result found")
        if choice == 3:
            return


if __name__ == "__main__":
    main()
