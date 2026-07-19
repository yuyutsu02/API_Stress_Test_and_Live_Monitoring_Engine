# API_Stress_Test_and_Live_Monitoring_Engine

# API Stress Test & Live Monitoring Engine

A performance testing framework designed to evaluate REST API endpoint reliability and visualize transaction metrics across dynamic endpoint distributions under variable load profiles.

---

## 🛠️ System Architecture & Workflow

This automation tool features a dual-mode design, allowing engineers to toggle between headless concurrent stress loading loops and an interactive visual telemetry display.

```text
                           ┌─────────────────────────┐
                           │    User Input Select    │
                           └────────────┬────────────┘
                                        │
                 ┌──────────────────────┴──────────────────────┐
                 ▼ (Input: "S")                                ▼ (Input: "L")
     ┌────────────────────────┐                   ┌────────────────────────┐
     │   Stress Test Mode     │                   │  Live Monitoring Mode  │
     │ ┌────────────────────┐ │                   │ ┌────────────────────┐ │
     │ │ThreadPoolExecutor  │ │                   │ │ Sequential Loops   │ │
     │ │ (4 Workers Concurrent)│                  │ │ (Dynamic Endpoints)│ │
     │ └─────────┬──────────┘ │                   │ └─────────┬──────────┘ │
     │           │            │                   │           │            │
     │     100 Async Calls    │                   │   Continuous Telemetry │
     │   [GET/POST/DELETE]    │                   │   Heartbeats Rendering │
     └───────────┬────────────┘                   └───────────┬────────────┘
                 │                                            │
                 ▼                                            ▼
     ┌────────────────────────┐                   ┌────────────────────────┐
     │ Terminal Aggregation   │                   │  Interactive Pygame UI │
     │  Metrics Log Summary   │                   │ Real-Time Latency Graph│
     └────────────────────────┘                   └────────────────────────┘
