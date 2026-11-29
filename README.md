# StockDesk Buni Backend

Separate Python service for server-side payment integrations. The StockDesk
MAUI application is offline-first; this service is intended to keep Buni
credentials and provider calls off Android and Windows clients.

## Current status

This is a layered project skeleton with separate application setup, API
controllers/router, and configuration. It exposes a health endpoint only. It
does **not** yet initiate STK pushes or exchange/revoke Buni tokens. The token
and revoke URLs are configured from the details provided, but the Buni OAuth
request format and the STK initiation/status/callback contract have not yet
been verified. No payment endpoint is exposed until those details are
confirmed.

The existing `InventoryPOS.Web` project is a separate `Hello World` stub; this
backend is independent and has its own Git repository.

## Local setup

1. Copy `.env.example` to `.env`.
2. Set `KCB_BUNI_CONSUMER_KEY` and `KCB_BUNI_CONSUMER_SECRET` locally. Map the
   correct Buni pair from `D:\InventoryPOS\.env`; that file has duplicate
   generic `Consumer_Key` and `Consumer_Secret` entries, so verify which pair
   belongs to Buni before copying. Do not paste credentials into chat or commit
   `.env`.
3. Create and activate a virtual environment, then install the project:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install -e ".[dev]"
   ```

4. Start the development server:

   ```powershell
   uvicorn stockdesk_backend.main:app --reload
   ```

5. Check `http://127.0.0.1:8000/health`.

Settings are defined in `src/stockdesk_backend/core/config.py`. They load the
named Buni environment variables and keep credentials as secret values. The
service currently does not transmit credentials to Buni. Do not expose a
development server directly to the internet.

## Project layout

```text
src/stockdesk_backend/
  api/
    controllers/        HTTP endpoint handlers
    router.py           API route aggregation
  core/
    config.py           Environment-based settings
  app.py                FastAPI application factory
  main.py               ASGI entry point
tests/
```

## Validation

```powershell
pytest
```

## Before enabling payments

- Confirm Buni's OAuth grant type, client authentication method, token response,
  token lifetime, and revoke request.
- Obtain Buni's STK push endpoint, request and response schemas, status-query
  endpoint, and callback verification rules from the Buni portal or KCB.
- Define how the StockDesk client authenticates to this service and how each
  payment is tied to the correct business and sale. The current MAUI app uses
  local accounts and has no authenticated Buni backend connection.
- Add durable payment-intent storage, idempotency, and reconciliation before
  allowing a sale to be marked paid.
- Keep Buni credentials and access tokens server-side. Do not return provider
  tokens to the app or treat an unverified client callback as proof of payment.
