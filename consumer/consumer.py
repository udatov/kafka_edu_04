import sys
import json
from confluent_kafka import Consumer

BOOTSTRAP = "localhost:9092"
GROUP_ID = "demo-consumer"
TOPICS = ["customers.public.users", "customers.public.orders"]

conf = {
    "bootstrap.servers": BOOTSTRAP,
    "group.id": GROUP_ID,
    "auto.offset.reset": "earliest",
    "enable.auto.commit": False,
}


def main():
    consumer = Consumer(conf)
    consumer.subscribe(TOPICS)
    print(f"Subscribed to: {TOPICS}")
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print(f"Consumer error: {msg.error()}", file=sys.stderr)
                continue
            key = msg.key().decode("utf-8") if msg.key() else None
            try:
                val = json.loads(msg.value())
            except Exception:
                val = msg.value().decode("utf-8")
            print(f"[{msg.topic()}] key={key} value={val}")
    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()

if __name__ == "__main__":
    main()
