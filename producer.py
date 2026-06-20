from kafka import KafkaProducer
import json
import time

# Producer: connects to the Kafka cluster and sends messages.
producer = KafkaProducer(
    # Initial broker(s) for contact; Kafka discovers the rest.
    bootstrap_servers="localhost:9092",

    # Convert Python dict -> JSON -> bytes.
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),

    # Convert key -> bytes.
    key_serializer=lambda k: k.encode("utf-8"),
)

# Send messages, one every few seconds.
for i in range(20):
    message = {"id": i, "product": "café", "quantity": i + 1}
    message2 = {"id": i, "cream": "face", "weight": i + 1}

    # send(): topic name, key (same key -> same partition), value.
    producer.send("commandes1", partition=0, key="client-A", value=message)
    producer.send("commandes1", partition=1, key="client-B", value=message2)

    print(f"Sent : {message}")
    print(f"Sent : {message2}")
    time.sleep(3)

# flush(): send buffered messages and wait for broker acks.
producer.flush()

# Close the connection.
producer.close()