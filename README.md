<p align="center">
<picture>
  <source media="(min-width: 700px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/hero-dark.svg">
  <source media="(min-width: 700px)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/hero-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/hero-m-dark.svg">
  <img src="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/hero-m-light.svg" width="100%" alt="Parigala Prashanth Kumar | AI and ML engineering student building local document search with Python, FastAPI and React.">
</picture>
</p>

## AI agents

I’m a final-year computer science student in Kurnool, India, graduating in June 2027. I use **OpenAI Codex** to build Python agents, write tests and debug tool calls. I’m looking for an entry-level AI engineering role focused on retrieval and agent evaluation.

### [IT support agent](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/tree/main/projects/ai-agents#it-support-agent)

A vague ticket like “It stopped working” should trigger a question. This Python agent compares the ticket with 24 examples across four support queues. It checks for a possible incident, retrieves a troubleshooting article or asks for clarification.

### [Billing review agent](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/tree/main/projects/ai-agents#billing-review-agent)

The agent compares invoices with orders and deliveries. Try `INV-103` to see it flag both an INR 800 price difference and a missing unit. If the order number is absent, it ranks candidate orders for a person to confirm.

Both agents use fictional data and keep a read-only tool trace. The local policy works offline, with optional Ollama tool selection.

[Run both agents](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/tree/main/projects/ai-agents#run-locally) · [Read the 20 tests](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/blob/main/projects/ai-agents/test_agents.py) · [Inspect the controller](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/blob/main/projects/ai-agents/engine.py)

## Credentials and training

- **AI Foundations** — OpenAI Academy
- **Agents and Workflows** — OpenAI Academy
- **SAP Joule Studio** — Introductory certificate

## Other AI projects

### [Digit Audit](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/tree/main/projects/digit-audit) · Machine learning

**What happens when a digit moves one pixel?** A support vector machine classified 358 of 360 original images correctly, but only 747 of 1,440 shifted views. Adding translations to the training set raised that second result to **1,426 of 1,440** while preserving the original accuracy.

[Run the experiment](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/tree/main/projects/digit-audit#reproduce-the-results) · [Python code](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/blob/main/projects/digit-audit/audit.py) · [Tests](https://github.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/blob/main/projects/digit-audit/test_audit.py)

### [GaiaOS](https://github.com/parigalaprashanthkumarkvsr-code/GENAI-APAC) · Generative AI

I built a flood-risk prototype for the Gen AI Academy APAC hackathon. A Cloudflare Worker combines rainfall forecasts and river discharge data, then asks Gemini for a structured assessment. If Gemini is unavailable, the dashboard labels the result as a rule-based estimate.

[Read the Worker code](https://github.com/parigalaprashanthkumarkvsr-code/GENAI-APAC/blob/main/src/index.js) · [Explore the API](https://github.com/parigalaprashanthkumarkvsr-code/GENAI-APAC#api)

### [CONSENSUS](https://github.com/parigalaprashanthkumarkvsr-code/portfolio#projects-featured) · Local document search

I wanted to ask questions about my notes and check the source files. CONSENSUS indexes documents in ChromaDB, retrieves relevant passages and sends them to Llama 3.2 through Ollama. A FastAPI endpoint returns the answer and source filenames.

[Project overview](https://github.com/parigalaprashanthkumarkvsr-code/portfolio#projects-featured) · Source code is private.

<p align="center">
<picture>
  <source media="(min-width: 700px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/quote-dark.svg">
  <source media="(min-width: 700px)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/quote-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/quote-m-dark.svg">
  <img src="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/quote-m-light.svg" width="100%" alt="How I work | Prepare passages, embed with Ollama, retrieve with ChromaDB and answer with Llama 3.2 and return source filenames.">
</picture>
</p>

## More work

[Healthcare AI](https://github.com/parigalaprashanthkumarkvsr-code/healthcare-ai) is a study site with 36 chapters, eight labs and 90 practice questions. I also build web applications with React, TypeScript and FastAPI. [Browse my portfolio](https://github.com/parigalaprashanthkumarkvsr-code/portfolio)

<p align="center">
<a href="https://www.linkedin.com/in/parigala-prashanth-kumar-a83514348/"><picture>
  <source media="(min-width: 700px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/connect-dark.svg">
  <source media="(min-width: 700px)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/connect-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/connect-m-dark.svg">
  <img src="https://raw.githubusercontent.com/parigalaprashanthkumarkvsr-code/parigalaprashanthkumarkvsr-code/475a314e0779704e5117cbb14c66a9e06e866a39/assets/profile/connect-m-light.svg" width="100%" alt="Connect with Parigala Prashanth Kumar on LinkedIn.">
</picture></a>
</p>

<p align="center"><a href="https://github.com/parigalaprashanthkumarkvsr-code/portfolio">Portfolio</a> · <a href="mailto:parigalaprashanthkumarkvsr@gmail.com">Email</a> · <a href="https://www.linkedin.com/in/parigala-prashanth-kumar-a83514348/">LinkedIn</a> · <a href="https://github.com/parigalaprashanthkumarkvsr-code/healthcare-ai">Healthcare AI</a> · <a href="https://github.com/parigalaprashanthkumarkvsr-code?tab=repositories">Repositories</a></p>
