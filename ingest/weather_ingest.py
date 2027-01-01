"""ingest/weather_ingest.py"""
from __future__ import annotations

import json
import logging
from pathlib import Path

from ingest.safe_ids import require_safe_id

log = logging.getLogger(__name__)

def ingest_weather(event_id: str) -> dict:
    event_id = require_safe_id(event_id)
    manual = Path(f"input/{event_id}_weather.json")
    if manual.exists():
        return json.loads(manual.read_text())
    packet = Path("input/current_event.json")
    if packet.exists():
        data = json.loads(packet.read_text())
        return data.get("weather", {})
    log.warning(f"No weather data for {event_id}.")
    return {}
