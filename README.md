# CreditPulse Platform

A secure credit score checking, monitoring, and financial insights platform built with FastAPI.

## Core Features
- **Soft-Pull Credit Checks:** Fetch credit reports without impacting user scores.
- **Consent Logging:** Captures immutable, timestamped user consent before any bureau request.
- **PII Encryption:** Protects sensitive identifiers (PAN/Tax ID, phone numbers) with AES-256-GCM encryption and automatic masking.
- **Score Breakdown & Monitoring:** Ready to integrate with CIBIL, Experian, Equifax, or CRIF.

## Tech Stack
- **Backend:** Python (FastAPI), Pydantic, HTTPX
- **Security:** AES-256-GCM field-level encryption, TLS 1.3 in transit

## Getting Started

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/credit-pulse-platform.git](https://github.com/YOUR-USERNAME/credit-pulse-platform.git)
   cd credit-pulse-platform
