registration = {
    "registration_id": "",
    "participant": "",
    "event_name": "",
    "event_type": "",
    "fee": 0.0,
    "status": "en attente"
}
registrations = []

file = open("event.txt", "a")
file.close()

file = open("event.txt", "r")
for line in file:
    values = line.strip().split(";")
    if len(values) == 6:
        reg = {
            "registration_id": values[0],
            "participant": values[1],
            "event_name": values[2],
            "event_type": values[3],
            "fee": float(values[4]),
            "status": values[5]
        }
        registrations.append(reg)
file.close()