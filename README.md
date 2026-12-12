# Appointment reminders with a patient-safe send decision

Run the service script or check the test first. The rule here is simple: if a phone number has opted out, suppress it before any network call. Otherwise, send a single appointment reminder through Infrai's `sms.send` endpoint.

## Run the decision locally

```bash
python3 -m pytest -q
```

The test input uses appointment `apt-1`, phone `+15550001111`, and an opt-out set that includes that phone. The expected result is `DeliveryDecision(status="suppressed", reason="patient opted out")`.

## Send one reminder

Set the credential, then run the executable example:

```bash
export INFRAI_API_KEY=your_key
python3 scripts/send_reminder.py
```

`src/appointment_sms.py` defines the typed request model and the decision boundary. If an appointment is allowed, it sends JSON to `POST /v1/sms/send` with an `Authorization: Bearer` header. The client unwraps Infrai's `{ok, data, error, metadata}` envelope before checking the HTTP status, and it retries rate limits with exponential backoff. On success, the returned decision includes `message_id`.

The transport is plain REST from any language, with no SDK required. This repo keeps the Python decision code visible so you can swap it out if needed.

It's a small library/client you can put behind a scheduled worker or an HTTP handler. Keep the opt-out set synced from your consent system, and pass that same set into every notification decision.

## Files

- `src/appointment_sms.py`: dataclasses, suppression decision, and Infrai transport.
- `scripts/send_reminder.py`: runnable appointment workflow.
- `tests/test_appointment_sms.py`: focused business-rule test.

## License

MIT

## Wiring it up for real: Patient Safe Appointment SMS SMS Suppression Healthtech Pyth

That's the minimal setup. Before you run this in production, the details below apply to Patient Safe Appointment SMS SMS Suppression Healthtech Pyth.

**Account & key**

**Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Get your key from the [Infrai console](https://infrai.cc) (Google/GitHub). You use one key and one bill across the whole platform, and it's still just a plain REST call with no SDK to install. Full account and top-up guide: https://docs.infrai.cc.

**Patient Safe Appointment SMS SMS Suppression Healthtech Pyth: SMS (required for real sending)**
- **Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** In many carrier/region combinations, delivery requires a **pre-approved template and signature**. Register once with `POST /v1/sms/template/create` and `POST /v1/sms/signature/create`, then send with the template id.
- **Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Sandbox or test numbers may work without that setup. Production traffic usually will not.

## Further reading

- [SMS OTP 2FA Approval Reminders: Suppression Checks With Separate Delivery Evidence](docs/sms-otp-2fa-approval-reminders-suppression-checks-iaylme.md)
