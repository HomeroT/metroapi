# MetroAPI

A Python ETL pipeline that fetches and parses real-time vehicle positions for Mexico City's Metrobus system from a GTFS-Realtime protobuf feed.

## Requirements

- Python 3.13+
- Dependencies: `requests`, `python-dotenv`, `gtfs-realtime-bindings`

## Setup

```powershell
# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install requests python-dotenv gtfs-realtime-bindings
```

Create a `config.env` file in the project root:

```env
API_URL=<pre-signed S3 URL for the Metrobus GTFS-RT feed>
```

> The pre-signed URL expires after ~12 hours. Replace it when expired.

## Usage

```powershell
# Fetch raw feed only
python models/consumer.py

# Fetch and parse vehicle positions
python models/transformer.py
```

## How it works

1. **Consumer** — downloads the raw GTFS-Realtime protobuf binary from the pre-signed S3 URL.
2. **Transformer** — parses the protobuf, extracts vehicle positions, and validates each record (speed bounds, Mexico City geographic bounding box, duplicate IDs). Invalid records are skipped and logged.
