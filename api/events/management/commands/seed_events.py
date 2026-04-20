import json
from events.models import Event

with open("data/geomonitor.json") as f:
    data = json.load(f)

for item in data["events"]:
    Event.objects.create(
        usgs_id=item["id"],
        magnitude=item["magnitude"],
        place=item["place"],
        time=item["time"],
        longitude=item["longitude"],
        latitude=item["latitude"],
        detail_url=item["detail_url"],
        felt=item.get("felt") or 0,
        tsunami=bool(item.get("tsunami", 0)),
        alert=item.get("alert") or "",
    )

print(f"Seeded {Event.objects.count()} events.")
