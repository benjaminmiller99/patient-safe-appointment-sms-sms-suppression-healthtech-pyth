import os

from src.appointment_sms import Appointment, InfraiClient, appointment_notification


def main() -> None:
    appointment = Appointment("apt-204", os.environ.get("PATIENT_PHONE", "+15550001111"), "Jordan", "2026-09-05 09:30")
    result = appointment_notification(appointment, set(), InfraiClient())
    print(result)


if __name__ == "__main__":
    main()

