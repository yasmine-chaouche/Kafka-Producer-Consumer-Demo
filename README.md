# Kafka Producer / Consumer Demo

A small Python project demonstrating how to produce and consume messages with [Apache Kafka](https://kafka.apache.org/) using the `kafka-python` library. It shows the core concepts of topics, partitions, keys, consumer groups, and offsets.

## Overview

The project contains two scripts:

- **`producer.py`** — Sends JSON messages to a Kafka topic, distributing them across two partitions using message keys.
- **`consumer.py`** — Reads messages from a specific partition of the topic and prints their metadata and content.

## Requirements

- Python 3.8+
- A running Kafka broker reachable at `localhost:9092`
- The `kafka-python` package:

```bash
pip install kafka-python
```

## Setup

1. Start a Kafka broker locally (for example via Docker or a standalone install) listening on `localhost:9092`.
2. Create the topic with at least two partitions:

```bash
kafka-topics.sh --create \
  --topic commandes1 \
  --partitions 2 \
  --bootstrap-server localhost:9092
```

## Usage

Run the consumer in one terminal:

```bash
python consumer.py
```

Run the producer in another terminal:

```bash
python producer.py
```

The producer sends a batch of messages every few seconds. The consumer prints each one as it arrives.

## How It Works

### Producer

- Connects to the cluster via `bootstrap_servers`.
- Serializes Python dictionaries to JSON, then to bytes, before sending.
- Uses message **keys** so messages with the same key always land in the same partition, preserving their relative order.
- Sends to two partitions (`client-A` → partition 0, `client-B` → partition 1).
- Calls `flush()` before closing to make sure all buffered messages are delivered.

### Consumer

- Belongs to a **consumer group** (`group_id`), which lets multiple consumers share partitions.
- Uses `auto_offset_reset="earliest"` to read from the beginning when no offset is stored.
- Explicitly assigns a single partition (`commandes1`, partition 1) instead of subscribing to the whole topic.
- Deserializes incoming bytes back into Python dictionaries.
- Auto-commit is enabled by default, so the group remembers its progress and resumes where it left off on restart.

## Key Concepts

| Concept | Description |
|---|---|
| **Topic** | A named stream of messages (`commandes1`). |
| **Partition** | A topic is split into partitions for parallelism and ordering. |
| **Key** | Determines which partition a message goes to; same key → same partition. |
| **Consumer group** | Members of a group divide partitions among themselves. |
| **Offset** | A message's position within a partition; tracks consumer progress. |

## Notes

- Field names in the messages (`produit`, `crème`, etc.) and the print statements are in French; adjust them as needed.
- To consume the other partition, change the partition number in `consumer.py`.