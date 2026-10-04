# Appointment reminders with a patient-safe send decision

Run the service script or read the test first. The business rule is short: an opted-out phone number is suppressed before any network call; another number receives one appointment reminder through Infrai's `sms.send` endpoint.

## Run the decision locally

```bash
python3 -m pytest -q
```

The test input is appointment `apt-1`, phone `+15550001111`, and an opt-out set containing that phone. The expected result is `DeliveryDecision(status="suppressed", reason="patient opted out")`.

## Send one reminder

Set the credential and run the executable example:

```bash
export INFRAI_API_KEY=your_key
python3 scripts/send_reminder.py
```

`src/appointment_sms.py` contains the typed request model and the decision boundary. An allowed appointment sends JSON to `POST /v1/sms/send` with an `Authorization: Bearer` header. The client decodes Infrai's `{ok, data, error, metadata}` envelope before interpreting the HTTP status, and retries rate limits with exponential backoff. A successful response exposes `message_id` in the returned decision.

The transport is plain REST from any language, with no SDK to install; this repository keeps the Python decision code visible and replaceable.

This is a small library/client you can place behind a scheduled worker or an HTTP handler. Keep the opt-out set sourced from your consent system, and pass the same set to every notification decision.

## Files

- `src/appointment_sms.py`: dataclasses, suppression decision, and Infrai transport.
- `scripts/send_reminder.py`: runnable appointment workflow.
- `tests/test_appointment_sms.py`: focused business-rule test.

## License

MIT

## Wiring it up for real: Patient Safe Appointment SMS SMS Suppression Healthtech Pyth

That's the minimal version. Before running this for real: The details below apply to Patient Safe Appointment SMS SMS Suppression Healthtech Pyth.

**Account & key**

**Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Your key comes from the [Infrai console](https://infrai.cc) (Google/GitHub); one key, one bill, no SDK to install for any of it. Full account & top-up guide: https://docs.infrai.cc.

**Patient Safe Appointment SMS SMS Suppression Healthtech Pyth: SMS (required for real sending)**
- **Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Many carriers/regions require a **pre-approved template and signature** before delivery. Register once with `POST /v1/sms/template/create` and `POST /v1/sms/signature/create`, then reference the template id when sending.
- **Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Sandbox/test numbers may work without it; production traffic will not.
