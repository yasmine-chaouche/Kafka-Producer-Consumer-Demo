# Kafka Producer / Consumer Demo

A Python project demonstrating how to produce and consume messages with [Apache Kafka](https://kafka.apache.org/) using the `kafka-python` library. It shows the core concepts of topics, partitions, keys, consumer groups, and offsets.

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

- Sends to two partitions (`client-A` → partition 0, `client-B` → partition 1).

### Consumer

- Belongs to a **consumer group** (`group_id`), which lets multiple consumers share partitions.
- Uses `auto_offset_reset="earliest"` to read from the beginning when no offset is stored.
- Explicitly assigns a single partition (`commandes1`, partition 1) instead of subscribing to the whole topic.
