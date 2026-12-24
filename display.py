from data import registrations
def search_registration(registration_id):

    for reg in registrations:
        if reg["registration_id"] == registration_id:
            print(reg)
            return
    print("Registration not found!")

def display_highest_fee():
    if len(registrations) == 0:
        print("No registrations!")
        return

    highest = registrations[0]
    for reg in registrations:
        if reg["fee"] > highest["fee"]:
            highest = reg
    print("Highest fee registration:")
    print(highest)

def display_registrations():

    if len(registrations) == 0:
        print("No registrations!")
        return

    for reg in registrations:
        print(reg)
def display_top_event_type():
    if len(registrations) == 0:
        print("No registrations!")
        return
    types = {}
    for reg in registrations:
        event_type = reg["event_type"]

        if event_type in types:
            types[event_type] = types[event_type] + 1
        else:
            types[event_type] = 1
    top_type = ""
    max_count = 0
    for event_type in types:

        if types[event_type] > max_count:
            max_count = types[event_type]
            top_type = event_type
    print("Most popular event type:", top_type)
    print("Number of registrations:", max_count)