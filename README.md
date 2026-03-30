# Edge Backend Simulator

`edge-backend-sim` is a lightweight backend service that simulates an industrial edge gateway for CNC machines, PLCs, and sensor networks.

## Purpose

The project demonstrates a realistic architecture for collecting telemetry at the edge, normalizing machine data, and exposing it to higher-level systems (MES/SCADA/ERP).

## Core Responsibilities

- Poll industrial devices over field protocols (Modbus TCP first)
- Aggregate and validate telemetry from multiple machine cells
- Provide a stable API for local dashboards and upstream services
- Isolate shop-floor communication from cloud-facing integrations

## Planned Modules

- `modbus_adapter.py`: Modbus TCP client for register polling
- `api/`: FastAPI endpoints for telemetry and health checks
- `services/`: domain services for acquisition and transformation

## Quick Start

1. Create a virtual environment
2. Install dependencies via Poetry
3. Run the backend API

## Versioning

The project follows GitFlow-style branching (`main`, `develop`, `feature/*`, `release/*`) and semantic versioning for releases.
