# Enterprise Sovereign AI Proxy with PII Redaction & Guardrails 

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/API-FastAPI-green)
![Redis](https://img.shields.io/badge/Cache-Redis-red)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

An enterprise-grade sovereign AI gateway and middleware proxy designed for heavily regulated sectors (government, finance, healthcare). It enforces strict data governance by automatically intercepting prompts, scrubbing Personally Identifiable Information (PII) at the edge, tracking multi-tenant rate limits, and maintaining compliance audit trails before routing payloads to underlying LLMs.

---

##  System Architecture & Workflow

```mermaid
graph TD
    A[Enterprise Client / Tenant] -->|"POST /v1/gateway/chat"| B[FastAPI Sovereign Gateway]
    B --> C[PII Guardrail Engine: Regex & Entity Inspection]
    C -->|"Violations Detected"| D[Audit Log & Redaction Stamp]
    C -->|"Clean Payload"| E[Redis Multi-Tenant Rate Limiter & Token Budgeting]
    D & E --> F[Secure Routing to Local / Sovereign LLM Backend]
    F --> G[JSON Response to Client]
```

Governance & PII Shield: Intercepts incoming prompts and dynamically scrubs sensitive patterns (emails, phone numbers, identifiers) before processing.

Multi-Tenant Rate Limiting: Enforces resource quotas and concurrency thresholds using a Redis-backed token bucket algorithm.

Audit Logging: Captures security events, tenant metrics, and compliance logs for auditing pipelines.

##  Technical Stack
API Framework: FastAPI & Uvicorn for asynchronous middleware routing.

State & Rate Limiting: Redis for high-performance multi-tenant token tracking.

Validation & Security: Pydantic for rigorous payload validation and custom regex policy enforcement.

Orchestration: Docker & Docker Compose for containerized microservice deployment.
