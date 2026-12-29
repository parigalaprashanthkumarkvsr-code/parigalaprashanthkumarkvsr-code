# Agent desk

Two read-only Python agents investigate fictional cases. Each agent selects tools based on the evidence gathered so far, records the results and gives a person the next decision. Both run locally without an API key.

## IT support agent

[Support logic](support.py) · [Shared controller](engine.py)

A ticket like “VPN disconnected for the whole team” leads to a possible incident and a scope check. “It stopped working” leads to a question about the affected service. The agent can also retrieve a troubleshooting article and draft a handoff.

The retriever compares word and bigram TF-IDF vectors against 24 fictional examples across network, identity, email and printing. It checks the best cosine similarity, the gap to the next queue and the service terms in the ticket. These thresholds are hand-set for the demo. Scores are similarities, not probabilities. Incident matching uses keywords and requires human confirmation.

## Billing review agent

[Invoice logic and sample data](billing.py) · [Regression tests](test_agents.py)

The agent looks up vendor records, duplicate invoice numbers, purchase orders and delivery counts. When an order reference is missing, character n-gram TF-IDF ranks orders for the same vendor. Only a person can confirm a suggested match. Exact comparisons use integer quantities and prices in paise.

| Input | What to look for |
| --- | --- |
| INV-101 | All checks pass, with a human handoff |
| INV-102 | A previously posted invoice stops the review early |
| INV-103 | A price difference of INR 800 and one undelivered unit |
| INV-104 | Missing reference with PO-71 suggested for confirmation |
| INV-105 | The order belongs to another vendor |
| INV-106 | The invoice exceeds both the ordered and the received quantities |

## Run locally

From this directory, use Python 3.12 in a virtual environment.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open [the local console](http://127.0.0.1:8765). Select an agent, run a sample and expand the trace. The support agent also accepts custom text. Use only fictional data.

For a command-line run or offline HTML replay, use these commands.

```bash
python demo.py support "VPN disconnected for the whole team"
python demo.py billing INV-103
python app.py --export
```

Open the generated `Agent-Demo.html` in a browser to replay 12 cases. It contains saved results and requires no server. New inputs require the Python console.

## How the agent loop works

1. Compute which tools are eligible from the current observations.
2. Choose a tool using the local policy. Optionally, when there are multiple choices, a local Ollama model can select the next one.
3. Check the selection against the allowed names, execute one read-only function and save its result.
4. Repeat until the investigation is complete or the eight-call limit is reached. If checks remain, send the case for manual review.

To try model selection, run Ollama locally with `llama3.2` available and use the console checkbox or `python demo.py billing INV-103 --ollama`. The model sees tool names and observations, and controls only the order of eligible checks. Invalid selections or a connection failure trigger the local policy and a warning. The audit trail identifies which steps used Ollama. The local policy and retrieval run without a language model.

## Verification and limits

The 20 unit tests exercise routing, uncertain requests, incident handling, duplicate detection, combined discrepancies, missing records, tool selection, fallback, step limits and unchanged fixture data. The Ollama adapter uses a simulated response in tests. No live LLM evaluation is claimed.

This AI-assisted portfolio prototype uses a small fixed set of examples, single-line invoices and simplified business rules. It has no connection to Jira, SAP or payment systems. It cannot modify tickets, accounts or payments. The checks demonstrate behavior on specific examples and do not establish real-world accuracy.
