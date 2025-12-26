# Locust Load Testing for Qdrant

A load testing script to measure how many concurrent users your Qdrant vector database can handle.

## Installation

```bash
pip install locust
```

## Usage


### 1. Run Locust

```bash

locust -f locustfile.py --host=http://localhost:6333
```

### 3. Open the Web Dashboard

Go to: **http://localhost:8089**

### 4. Configure the Test

| Field | Recommended Value |
|-------|-------------------|
| **Number of users** | Start with `100`, increase to find limits |
| **Spawn rate** | `10` (users/second) |

### 5. Click "Start Swarming"

## Understanding Results

| Metric | Good | Warning | Bad |
|--------|------|---------|-----|
| **Requests/sec** | Stable | Fluctuating | Dropping |
| **Response time (50%)** | <100ms | 100-500ms | >500ms |
| **Failure rate** | 0% | <1% | >1% |

## What the Test Does

| Task | Weight | Description |
|------|--------|-------------|
| Vector Search | 10x | Searches with random 1536-dim vectors |
| List Collections | 3x | Gets all collections |
| Collection Info | 1x | Gets specific collection info |

## Headless Mode (No UI)

```bash
# Run for 60 seconds with 500 users
locust -f locustfile.py \
  --host=http://localhost:6333 \
  --headless \
  --users 500 \
  --spawn-rate 10 \
  --run-time 60s
```

## Example Output

```
Type     Name              #Reqs   Fails  Avg   50%   95%   99%  RPS
POST     Vector Search     12847   0      45    32    98   156  428.2
GET      List Collections   3854   0      12     8    28    45  128.5
GET      Collection Info    1284   0      15    10    35    52   42.8
-----------------------------------------------------------------
         Total             17985   0      35    25    78   132  599.5
```

This means: **~600 requests/second with 0% failures** = healthy system.
