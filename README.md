
# Vendor Risk Memory Agent

A third-party risk (TPRM) assistant that **remembers every vendor's history** and gets sharper with every review. It uses [Hindsight](https://github.com/vectorize-io/hindsight) as its memory layer, so an analyst no longer has to re-read old assessments, audit findings and payment notes before each decision.

**Live demo:** _https://vendor-risk-agent-qf2ryeyq29li6hzulixw5b.streamlit.app/_

## The problem

Risk analysts review the same vendors again and again: a bank-detail change request, an urgent invoice, a late remediation, a new subprocessor. The context that matters (the missed deadline from March, the phishing attempt from July, the decision you made last month) lives in scattered tickets and emails. A stateless chatbot sees none of it, so every answer starts from zero.

## What it does

1. You pick a vendor and describe a new case (for example, "vendor emailed a bank detail change and wants an urgent $48,000 payment").
2. With memory **off**, the agent gives a generic answer.
3. With memory **on**, Hindsight reasons over that vendor's stored history under a risk-analyst mission and hard rules, and returns a risk level, reasons that cite the history, and recommended actions.
4. You record your decision (Approve, Escalate or Reject) with a reason. It is saved back to memory, so the next review of that vendor reflects it.
5. An observations panel shows the beliefs Hindsight has consolidated about the vendor.

## How Hindsight memory is used

| Hindsight feature | Where it is used in this project |
|---|---|
| `retain` | Stores each vendor's history (assessments, findings, remediation promises, payment and bank-detail events) and every analyst decision. |
| `reflect` | The main assessment. Hindsight gathers evidence from the bank and answers under the bank's mission, disposition and directives. The facts it used are shown in the "What Hindsight recalled" panel. |
| `recall` | Fallback evidence retrieval if `reflect` fails, and the source of the observations panel. |
| Bank mission and disposition | Set once through `update_bank_config`: a risk-analyst mission and a skeptical disposition. |
| Directives | Three hard rules: verify bank changes by phone using previously known contact details, always cite specific history, and escalate vendors with repeated missed deadlines. |
| Observations | Beliefs Hindsight consolidates from many facts, queried with `recall(types=["observation"])`. They change as you add decisions. |

Memory is the point of the app: the toggle in the sidebar lets you compare the same case with and without it.

## Data

All vendors, dates and amounts are **synthetic**. `seed_data.py` defines 24 fictional vendors with 77 events of history, including repeated missed deadlines, duplicate invoices, a phishing-style bank change, ownership changes and a clean top-tier vendor.

## Project structure

```
app.py            Streamlit app (UI, Hindsight calls, Groq baseline)
seed_data.py      Synthetic vendors and example cases
requirements.txt  Python dependencies
.streamlit/       Theme settings
```

## Setup

You need Python 3.10 or newer, a [Hindsight Cloud](https://ui.hindsight.vectorize.io) account and a [Groq](https://groq.com) API key.

```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
python -m pip install -r requirements.txt
```

Create a `.env` file in the project folder (never commit it):

```
HINDSIGHT_API_KEY=your_key
HINDSIGHT_BASE_URL=https://api.hindsight.ai
GROQ_API_KEY=your_key
```

Run the app:

```bash
python -m streamlit run app.py
```

On the first run, open **Setup** in the sidebar and click **Configure agent** once, then **Load vendor history** once. Loading 24 vendors takes a few minutes. Wait about a minute before the first review so Hindsight can process the memories. Clicking either button again can create duplicates.

## Demo walkthrough

1. Choose **Vandelay Import Export** with the bank-change case. Turn memory off and click **Review this case**.
2. Turn memory on and review again. The answer now cites the earlier phishing attempt.
3. Click **Reject** with a short reason and wait about 30 seconds.
4. Review again, then open **Show learned observations**.
5. Repeat with **Hooli Payments** or **Cyberdyne Robotics Support** to see repeated-failure patterns.

## Limitations

- The data is synthetic, and there is no real vendor or payment system integration.
- The recalled-facts panel shows what Hindsight returned. The wording of facts is decided by Hindsight's extraction, so it can differ from the seed text.
- Observations are built in the background and can take a minute or two to appear.
- Memory-off answers and the fallback path use a Groq model, so results can vary slightly between runs.
- There is no login or per-user separation. All reviewers share one memory bank.

## Links

- Hindsight on GitHub: https://github.com/vectorize-io/hindsight
- Hindsight documentation: https://hindsight.vectorize.io/
- What is agent memory: https://vectorize.io/what-is-agent-memory
