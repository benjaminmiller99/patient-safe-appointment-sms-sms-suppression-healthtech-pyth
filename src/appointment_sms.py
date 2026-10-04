"""Patient-safe appointment SMS decisions and an Infrai transport."""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


class InfraiError(RuntimeError):
    def __init__(self, code: str, detail: Any, status: int):
        super().__init__(f"{code}: {detail}")
        self.code, self.detail, self.status = code, detail, status


class InfraiClient:
    def __init__(self, api_key: str | None = None, base_url: str = "https://api.infrai.cc"):
        self.api_key = api_key or os.environ.get("INFRAI_API_KEY")
        if not self.api_key:
            raise ValueError("INFRAI_API_KEY is required")
        self.base_url = base_url.rstrip("/")

    def send_sms(self, to: str, text: str) -> dict[str, Any]:
        # Infrai capability: sms.send
        payload = {"to": to, "body": text}
        for attempt in range(4):
            request = urllib.request.Request(
                self.base_url + "/v1/sms/send",
                data=json.dumps(payload).encode(),
                headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=15) as response:
                    status, raw, retry_after = response.status, response.read(), None
            except urllib.error.HTTPError as exc:
                status, raw, retry_after = exc.code, exc.read(), exc.headers.get("Retry-After")
            except urllib.error.URLError as exc:
                if attempt == 3:
                    raise RuntimeError(f"transport error: {exc.reason}") from exc
                time.sleep(2**attempt)
                continue
            envelope = json.loads(raw.decode())
            if envelope.get("ok"):
                return envelope.get("data", {})
            error = envelope.get("error", {})
            if status == 429 and attempt < 3:
                delay = float(retry_after) if retry_after else 2**attempt
                time.sleep(delay)
                continue
            raise InfraiError(error.get("code", "REQUEST_REJECTED"), error, status)
        raise RuntimeError("request retry limit reached")


@dataclass(frozen=True)
class Appointment:
    appointment_id: str
    patient_phone: str
    patient_name: str
    starts_at: str


@dataclass(frozen=True)
class DeliveryDecision:
    status: str
    reason: str
    message_id: str | None = None


def appointment_notification(
    appointment: Appointment,
    opted_out_numbers: set[str],
    client: InfraiClient,
) -> DeliveryDecision:
    """Return a visible decision; opted-out patients never reach the API."""
    if appointment.patient_phone in opted_out_numbers:
        return DeliveryDecision("suppressed", "patient opted out")
    text = f"Hi {appointment.patient_name}, reminder: appointment {appointment.appointment_id} starts {appointment.starts_at}."
    result = client.send_sms(appointment.patient_phone, text)
    return DeliveryDecision("sent", "notification accepted", result.get("message_id"))
