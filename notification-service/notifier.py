import redis
import json
import time

r = redis.Redis(host="redis", port=6379, decode_responses=True)

print("Notification Service Running")

while True:

    event = r.rpop("processed_events")

    if event:

        event_data = json.loads(event)

        print("Sending Notification for Event:", event_data["id"])

    time.sleep(2)