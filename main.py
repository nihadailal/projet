from data import registrations
from management import add_registration, delete_registration, update_registration_status
from display import search_registration, display_highest_fee, display_registrations, display_top_event_type

def display_menu():
    print("\n1. Register")
    print("2. Delete")
    print("3. Search")
    print("4. Highest fee")
    print("5. Display all")
    print("6. Update status")
    print("7. Most popular event type")
    print("0. Quit")

def main():

    while True:
        display_menu()
        choice = input("Your choice: ")

        if choice == "1":
            reg = {
                "registration_id": input("ID: "),
                "participant": input("Participant: "),
                "event_name": input("Event: "),
                "event_type": input("Type: "),
                "fee": float(input("Fee: ")),
                "status": input("Status: ")
            }
            add_registration(reg)

        elif choice == "2":
            delete_registration(input("ID: "))

        elif choice == "3":
            search_registration(input("ID: "))

        elif choice == "4":
            display_highest_fee()
        elif choice == "5":
            display_registrations()
        elif choice == "6":
            registration_id = input("ID: ")
            status = input("New status: ")
            update_registration_status(registration_id, status)
        elif choice == "7":
            display_top_event_type()
        elif choice == "0":
            file = open("event.txt", "w")
            for reg in registrations:
                line = reg["registration_id"] + ";" + reg["participant"] + ";" + reg["event_name"] + ";" + reg["event_type"] + ";" + str(reg["fee"]) + ";" + reg["status"] + "\n"
                file.write(line)
            file.close()
            print("Data saved!")
            break
        else:
            print("Invalid choice!")

main()