doctor_schedule = {
    "cardiologist": {
        "tomorrow": ["10:00 AM","2:00 PM","4:00 PM"]
    }
}

booked_slots = []

def check_availability(doctor,date):
    return doctor_schedule.get(doctor,{}).get(date,[])

def book_appointment(patient_id,doctor,date,slot):

    if slot in booked_slots:
        return {
            "status":"conflict",
            "message":"Slot already booked",
            "alternatives":["2:00 PM","4:00 PM"]
        }

    booked_slots.append(slot)

    return {
        "status":"confirmed",
        "patient_id":patient_id,
        "doctor":doctor,
        "slot":slot
    }

def cancel_appointment(slot):

    if slot in booked_slots:
        booked_slots.remove(slot)
        return {"status":"cancelled"}

    return {"status":"not_found"}
