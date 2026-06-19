# Verification Guide

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Start the Flask server

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

Leave this terminal running.

## 3. Test /health locally

Open a new terminal and run:

```bash
curl http://localhost:5000/health
```

Expected response:
```json
{"status": "ok"}
```

## 4. Test /webhook-test locally

```bash
curl -X POST http://localhost:5000/webhook-test \
  -d "From=1234567890&To=0987654321&CallUUID=test-uuid"
```

Expected response (Plivo XML):
```xml
<Response><Speak>Hello, this is a test</Speak></Response>
```

Also check your Flask terminal — it should print the incoming data:
```
Incoming webhook data: {'From': '1234567890', 'To': '0987654321', 'CallUUID': 'test-uuid'}
```

## 5. Expose with ngrok

In a third terminal:

```bash
ngrok http 5000
```

You'll see output like:
```
Forwarding  https://abc123.ngrok-free.app -> http://localhost:5000
```

Copy the `https://...ngrok-free.app` URL.

## 6. Test /health via ngrok

```bash
curl https://<your-ngrok-url>/health
```

Expected: `{"status": "ok"}`

## 7. Test /webhook-test via ngrok

```bash
curl -X POST https://<your-ngrok-url>/webhook-test \
  -d "From=1234567890&To=0987654321&CallUUID=test-uuid"
```

Expected: same Plivo XML response as step 4.

## 8. (Optional) View ngrok request inspector

Open in browser: http://127.0.0.1:4040

This shows every request ngrok forwarded — useful for debugging.

---

All steps passing = server is working and publicly reachable.
