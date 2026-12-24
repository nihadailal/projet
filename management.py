from data import registrations
def add_registration(registration):

    for reg in registrations:
        if reg["registration_id"] == registration["registration_id"]:
            print("ID already exists!")
            return

    if registration["status"] not in ["confirmé", "en attente"]:
        print("Invalid status!")
        return

    registrations.append(registration)

    print("Registration added successfully!")

def delete_registration(registration_id):

    for reg in registrations:
        if reg["registration_id"] == registration_id:
            registrations.remove(reg)
            print("Registration deleted!")
            return

    print("Registration not found!")

def update_registration_status(registration_id, status):

    for reg in registrations:
        if reg["registration_id"] == registration_id:

            if status == "confirmé" or status == "en attente":
                reg["status"] = status
                print("Status updated!")
            else:
                print("Invalid status!")

            return
    print("Registration not found!")