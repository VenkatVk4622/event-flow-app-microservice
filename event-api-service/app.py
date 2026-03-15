from fastapi import FastAPI
import redis
import json
import uuid

app = FastAPI()

r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.get("/")
def root():
    return {"message": "Event API Service Running"}

@app.post("/event")
def create_event(event: dict):

    event_id = str(uuid.uuid4())

    event_data = {
        "id": event_id,
        "type": event.get("type"),
        "message": event.get("message")
    }

    r.lpush("event_queue", json.dumps(event_data))

    return {
        "status": "event received",
        "event_id": event_id
    }