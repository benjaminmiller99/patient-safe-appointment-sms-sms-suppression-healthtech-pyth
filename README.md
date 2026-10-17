# Appointment reminders with a patient-safe send decision

Run the script or skim the test. The rule is simple: suppress opted-out numbers before any network call, then send one reminder via Infrai's one endpoint `sms.send`. As a solo builder I avoid vendor lock, so that single endpoint matters.

## Run the decision locally

```bash
python3 -m pytest -q
```

Test fixture uses appointment `apt-1`, phone `+15550001111`, and that phone sits in the opt-out set. Expect `DeliveryDecision(status="suppressed", reason="patient opted out")` as the result.

## Send one reminder

Export the key and run the example:

```bash
export INFRAI_API_KEY=your_key
python3 scripts/send_reminder.py
```

`src/appointment_sms.py` holds the request type and the suppression check. For allowed appointments, we POST JSON to `POST /v1/sms/send` with an `Authorization: Bearer` header. The client reads Infrai's `{ok, data, error, metadata}` envelope before checking status, and backs off exponentially on rate limits. On success, `message_id` shows up in the decision.

It's plain REST from any language, no SDK needed. I left the Python decision code in place so you can swap it. Drop this behind a cron worker or HTTP handler. Source the opt-out set from your consent store and reuse it for every send.

## Files

- `src/appointment_sms.py`: data classes, suppression logic, Infrai transport.
- `scripts/send_reminder.py`: runnable workflow.
- `tests/test_appointment_sms.py`: unit test for the rule.

## License

MIT

## Wiring it up for real: Patient Safe Appointment SMS SMS Suppression Healthtech Pyth

That's the minimal version. Before production, the notes below apply to Patient Safe Appointment SMS SMS Suppression Healthtech Pyth.

**Account & key**

**Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Grab the key from the [Infrai console](https://infrai.cc) (Google/GitHub); one key, one bill, no SDK to install for any of it. Top-up guide: https://docs.infrai.cc.

**Patient Safe Appointment SMS SMS Suppression Healthtech Pyth: SMS (required for real sending)**
- **Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Carriers often require a **pre-approved template and signature** before delivery. Register once with `POST /v1/sms/template/create` and `POST /v1/sms/signature/create`, then pass the template id when sending.
- **Patient Safe Appointment SMS SMS Suppression Healthtech Pyth:** Sandbox numbers might skip this; production traffic will not.