from kafka import KafkaConsumer, TopicPartition
import json

# Consumer subscribed to the topic.
consumer = KafkaConsumer(
    # Topic(s) to listen to.
    # "commandes1",

    # Initial cluster contact point.
    bootstrap_servers="localhost:9092",

    # Consumer group: members share partitions among themselves.
    # group_id="facturation",
    group_id="facturation2",

    # Where to start when no offset is stored:
    # "earliest" -> from the first message; "latest" -> only new ones.
    auto_offset_reset="earliest",

    # Convert received bytes -> Python dict.
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
)
partition = TopicPartition("commandes1", 1)
consumer.assign([partition])

print("Waiting for messages...")

# Blocking loop: fires on each new message (infinite iterator).
for message in consumer:
    # Each message carries metadata: partition, offset, key, value.
    print(
        f"Partition {message.partition} | offset {message.offset} "
        f"| key {message.key.decode()} | {message.value}"
    )
