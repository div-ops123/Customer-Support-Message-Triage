# **Customer Support Message Triage**

A small Python CLI application powered by an LLM API.

## **Purpose**

Help a support operator understand, classify and prioritize incoming customer messages.

## Run:
```bash
PYTHONPATH=src python -m support_triage.main
```


## **Input**
- One plain-text customer message.
- No images, videos, audio or attachments.

## **Processing**
- Validate input.
- Classify the message.
- Determine priority.
- Generate a concise summary.

## **Output**
Structured JSON containing:
- category
- priority
- summary

## **Engineering requirements**
- LLM API integration.
- Structured output and schema validation.
- API timeout and error handling.
- Basic usage tracking.
- Configuration management.

## Failure Behavior:

<!-- B. Invalid Output JSON
1. Attempt to parse the response.
2. Validate it against your schema.
3. If invalid, record the validation failure.
4. Display a friendly processing error. -->

- Input character limit: determine it after selecting LLM provider.
- Native structured output: investigate it when selecting the provider.
- Invalid JSON: parse → validate → log failure → return a friendly error.
- Timeout: stop waiting → display a friendly message → ask the user to retry.

### What categories should the model return?
In a real business, the business defines its categories according to its products, services and support operations.

But since this is a learning project, I'd start with these seven categories:
| Category | Meaning |
|---|---|
| `order_issue` | Order status, missing orders, delivery problems |
| `billing_payment` | Payments, charges, invoices, refunds |
| `account_access` | Login, registration, account problems |
| `product_issue` | Defective products, damaged items, product malfunctions |
| `technical_issue` | Software bugs, errors, website or application problems |
| `product_inquiry` | Questions about features, pricing, availability or specifications |
| `other` | Requests that don't fit the categories above |
| `unclear` |

- category: other means the message is understandable but doesn't fit the defined categories.
- category: unclear means there isn't enough information to classify it.
- priority: unknown means there isn't enough information to determine urgency.

### What priority levels should exist?
Low, Medium, High, unknown

### What should happen when information is missing?
can use cateogry: other, and priority: unknown when uncertain

### output schema
| Field | Purpose |
|---|---|
| `category` | Identify the type of customer request
| `priority` | Determine its urgency
| `summary` |  Condense the customer's central issue

### Log Basic information
Every time this application calls the LLM, record some information about that request.

| Information | Why record it?
|---|---|
| Timestamp |  When was the request made?
| Model name | Which LLM processed it?
| Input length | How much text was sent?
| Input tokens | How many input tokens were consumed?
| Output tokens	| How many output tokens were generated?
| Latency	    |    How long did the API request take?
| Status	    |    Success or failure?
| Error type	|    What went wrong, if anything?