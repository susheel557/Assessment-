# monday.com Founder Queries Agent

## Overview

This project implements a **founder-level business intelligence agent** that integrates with monday.com and answers natural-language questions about **revenue, execution, pipeline health, and operational risk**.

The agent is designed for **real-world, messy business data**. It cleans and joins data across multiple boards, handles missing or inconsistent fields gracefully, and provides **explainable insights** instead of hallucinated answers.

---

## What the Agent Does

- Connects to monday.com via API (no hardcoded data)
- Reads data from **Deals** and **Work Orders** boards
- Normalizes inconsistent formats (dates, text, numbers)
- Joins data across boards using best-effort matching
- Interprets ambiguous founder-style questions
- Returns contextual, business-focused answers
- Surfaces data gaps explicitly (e.g. revenue without pipeline backing)

---

## Architecture (High-Level)

monday.com
↓
monday_client.py (API integration)
data_cleaner.py (cleaning & normalization)
joiner.py (cross-board joins)
insight_engine.py (business metrics)
agent.py (question routing)
run_agent.py (interactive CLI)
Query Parsing:
query_parser.py performs lightweight semantic intent extraction, keeping query interpretation separate from business logic and allowing future expansion (e.g., LLM-based parsing).


Each module has a single responsibility and can be extended independently.

---

## Design Choices & Reasoning

- **Deterministic agent (no LLM):**
  - Avoids hallucinations on incomplete data
  - Ensures answers are auditable and explainable
  - Handles ambiguity via clarification rather than guessing

- **Messy data handling:**
  - Missing values are preserved
  - Inconsistent identifiers are not force-joined
  - Data gaps are surfaced as business risks

- **Lightweight query interpretation:**
  - Maps business language (e.g. “pipeline”, “executed work”) to domain concepts
  - Routes questions using explicit rules

The architecture allows an LLM layer to be added later if needed, without changing core logic.

---

## How to Run

### 1. Setup

Create a `.env` file:
```env
MONDAY_API_KEY=your_api_key_here
DEALS_BOARD_ID=your_deals_board_id
WORK_ORDERS_BOARD_ID=your_work_orders_board_id
Install dependencies:

pip install -r requirements.txt
2. Run the Agent
python run_agent.py
You can now ask unlimited founder-style questions.
Type exit to quit.

Example Questions
How much revenue is at risk?

What is the total revenue executed so far?

What work is executed without pipeline?

Which work orders do not have deals?

Summarize revenue risk for the company

Give me a summary of operations

Example Output
Question: What work is executed without pipeline?

Answer:
There are 95 executed work orders without pipeline backing.
Examples:
DEAL001 WOCOMPANY_002 completed
DEAL003 WOCOMPANY_002 executed until current month 3000.00
...
Limitations & Future Improvements
Current limitations:

Identifier mismatch across boards limits joins

No forecasting or predictive analytics

No write-back actions to monday.com

Possible extensions:

LLM-based conversational layer

Automated alerts or dashboards

Summary
This agent demonstrates how to build a resilient, explainable BI system that works with real operational data, prioritizing correctness, transparency, and executive trust.
