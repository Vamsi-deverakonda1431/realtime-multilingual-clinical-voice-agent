from scheduler.appointment_engine import (
    book_appointment,
    cancel_appointment
)

from services.language_detection.detect import detect_language

from memory.session_memory.redis_memory import (
    save_session,
    get_session
)

def process_request(user_text):

    session_id = "patient_101"

    memory = get_session(session_id)

    language = detect_language(user_text)

    text = user_text.lower()

    if "book" in text or language in ["Hindi","Tamil"]:

        result = book_appointment(
            "P101",
            "cardiologist",
            "tomorrow",
            "10:00 AM"
        )

        save_session(
            session_id,
            {
               "last_intent":"booking",
               "doctor":"cardiologist"
            }
        )

    elif "cancel" in text:

        result = cancel_appointment(
            "10:00 AM"
        )

    else:

        result = {
           "memory":memory,
           "message":"Request unclear"
        }

    result["detected_language"]=language

    return result
