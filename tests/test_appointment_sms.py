from src.appointment_sms import Appointment, DeliveryDecision, appointment_notification


class NeverCalled:
    def send_sms(self, to: str, text: str):
        raise AssertionError("suppressed patients must not be sent")


def test_opt_out_suppresses_appointment_message():
    appointment = Appointment("apt-1", "+15550001111", "Pat", "tomorrow 10:00")
    result = appointment_notification(appointment, {appointment.patient_phone}, NeverCalled())
    assert result == DeliveryDecision("suppressed", "patient opted out")

