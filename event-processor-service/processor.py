import redis
import json
import time

r = redis.Redis(host="redis", port=6379, decode_responses=True)

print("Processor Service Started")

while True:

    event = r.rpop("event_queue")

    if event:
        event_data = json.loads(event)

        print("Processing Event:", event_data)

        r.lpush("processed_events", json.dumps(event_data))

    time.sleep(2)