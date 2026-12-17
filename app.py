import html
import os
import re
from datetime import date

import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

BANK = "vendor-risk-agent"
MODEL = "openai/gpt-oss-120b"

st.set_page_config(page_title="Vendor Risk Memory Agent", page_icon="🛡️", layout="wide")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.block-container { padding-top: 2rem; max-width: 1200px; }
footer { visibility: hidden; }

.hero {
    background: linear-gradient(135deg, #F59E0B 0%, #EA580C 55%, #BE185D 100%);
    border-radius: 20px; padding: 32px 36px; margin-bottom: 26px;
    box-shadow: 0 10px 28px rgba(234, 88, 12, .28);
}
.hero h1 { margin: 0; font-size: 2.2rem; font-weight: 700; color: #fff; }
.hero p { margin: 8px 0 0; color: #FFF1E0; font-size: 1.02rem; }
.pill {
    display: inline-block; padding: 4px 12px; border-radius: 999px;
    background: rgba(255,255,255,.22); color: #fff; font-size: .78rem;
    margin: 16px 8px 0 0;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF; border: 1px solid #F3D9BF !important;
    border-radius: 16px; box-shadow: 0 4px 14px rgba(180, 90, 30, .08);
}
section[data-testid="stSidebar"] { background: #FFF1E0; border-right: 1px solid #F3D9BF; }

.mem {
    background: #FFF4E6; border-left: 4px solid #F97316; border-radius: 10px;
    padding: 12px 16px; margin-bottom: 10px; color: #5A3A22; font-size: .92rem;
}
.badge {
    display: inline-block; padding: 6px 16px; border-radius: 999px;
    font-weight: 700; font-size: .85rem; letter-spacing: .05em; margin-bottom: 12px;
}
.badge-low { background: #DCFCE7; color: #166534; border: 1px solid #16A34A; }
.badge-medium { background: #FEF3C7; color: #92400E; border: 1px solid #D97706; }
.badge-high { background: #FFEDD5; color: #9A3412; border: 1px solid #EA580C; }
.badge-critical { background: #FEE2E2; color: #991B1B; border: 1px solid #DC2626; }
.badge-unknown { background: #F5F5F4; color: #57534E; border: 1px solid #A8A29E; }
.tag { display: inline-block; font-size: .8rem; color: #8A6A52; margin-left: 10px; }

div.stButton > button {
    border-radius: 12px; font-weight: 600; padding: .55rem 1.2rem;
    border: 1px solid #EA580C; color: #9A3412; background: #FFFFFF;
    transition: all .15s ease;
}
div.stButton > button:hover { transform: translateY(-1px); border-color: #C2410C; color: #7C2D12; }
div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #F59E0B, #EA580C); color: #fff; border: none;
}
</style>
""",
    unsafe_allow_html=True,
)


def risk_level(text: str):
    m = re.search(r"risk level[^A-Za-z]*(low|medium|high|critical)", text, re.I)
    return m.group(1).lower() if m else None

# ---------------------------------------------------------------
# Synthetic vendor history (this is what the agent will "remember")
# ---------------------------------------------------------------
SEED = {
    "Acme Cloud": [
        "2026-03-31: Acme Cloud missed its MFA remediation deadline after a critical audit finding.",
        "2026-06-12: Acme Cloud was granted a second extension and promised MFA enforcement by September. It was not delivered.",
        "2026-07-20: Acme Cloud SOC 2 Type II report showed 2 exceptions in quarterly access reviews.",
        "2026-08-18: Acme Cloud changed its bank details once. Analyst verified by phone call and approved.",
    ],
    "Northwind Payroll Services": [
        "2026-02-10: Northwind Payroll Services has a clean SOC 2 Type II report and a current ISO 27001 certificate.",
        "2026-09-01: Northwind Payroll Services invoices about $12,000 monthly on net-30 terms. Analyst approved every invoice so far with no discrepancies.",
    ],
    "Globex Logistics": [
        "2026-05-04: Globex Logistics has an open critical finding on subcontractor oversight, still not remediated.",
        "2026-10-09: Globex Logistics received a bank detail change request from a lookalike email domain (globex-logistics.co). Analyst REJECTED it as suspected vendor impersonation.",
    ],
    "Initech Analytics": [
        "2026-04-15: Initech Analytics penetration test found 3 high findings. All were fixed, but 6 weeks late.",
        "2026-09-28: Initech Analytics invoices spike near quarter end. A $40,000 invoice was approved after verification with the vendor contact.",
    ],
    "Umbrella Data Labs": [
        "2026-07-02: Umbrella Data Labs has no SOC 2 report. Its security questionnaire answers were inconsistent between two submissions.",
        "2026-11-14: Umbrella Data Labs went through an ownership change and has not notified us of updated contacts.",
    ],
    "Stark Facilities": [
        "2026-03-03: Stark Facilities provides physical facilities services only, with no access to systems or data. Low inherent risk.",
        "2026-07-22: Stark Facilities submitted a duplicate invoice, which was flagged and refunded.",
    ],
}

SCENARIOS = {
    "Bank detail change + urgent invoice": "Vendor emailed to change its bank account details and asks for urgent payment of a $48,000 invoice this week.",
    "Annual security reassessment": "It is time for the annual security reassessment. The vendor submitted a new questionnaire.",
    "Unusual invoice amount": "Vendor submitted an invoice for $95,000, which is much larger than usual.",
}

# ---------------------------------------------------------------
# Setup
# ---------------------------------------------------------------
missing = [k for k in ("HINDSIGHT_API_KEY", "HINDSIGHT_BASE_URL", "GROQ_API_KEY") if not os.getenv(k)]
if missing:
    st.error("Missing in your .env file: " + ", ".join(missing))
    st.stop()


@st.cache_resource
def get_clients():
    h = Hindsight(
        base_url=os.getenv("HINDSIGHT_BASE_URL"),
        api_key=os.getenv("HINDSIGHT_API_KEY"),
    )
    g = Groq(api_key=os.getenv("GROQ_API_KEY"))
    return h, g


hs, groq_client = get_clients()


def recall_memories(vendor: str, case: str):
    res = hs.recall(bank_id=BANK, query=f"{vendor}: {case}")
    return [r.text for r in res.results][:8]


def ask_llm(vendor: str, case: str, memories):
    history = "\n".join(f"- {m}" for m in memories) if memories else "None provided."
    system = (
        "You are a third-party risk analyst assistant. Given a vendor and a new case, reply with:\n"
        "1. Risk level: Low, Medium, High or Critical\n"
        "2. Key reasons (2-4 bullets)\n"
        "3. Recommended actions (2-4 bullets)\n"
        "Use the vendor history when it is provided and refer to it specifically. "
        "If no history is provided, say you have limited context. Be concise."
    )
    user = f"Vendor: {vendor}\nNew case: {case}\n\nVendor history:\n{history}"
    resp = groq_client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.2,
    )
    return resp.choices[0].message.content


MISSION = (
    "You are a senior third-party risk analyst assistant. You track each vendor's security "
    "assessments, audit findings, remediation promises, payment and bank-detail behavior, and "
    "the analyst's past decisions. Prioritize repeated failures, broken promises, and patterns "
    "that resemble past rejected cases. Always cite specific history and give a risk level of "
    "Low, Medium, High or Critical."
)

DIRECTIVES = [
    ("Verify bank changes", "Never recommend approving a vendor bank detail change without independent phone verification using previously known contact details."),
    ("Cite history", "Always reference specific past findings or decisions for the vendor when they exist. If none exist, say history is limited."),
    ("Escalate repeat failures", "If a vendor has missed a remediation deadline more than once, recommend escalation instead of another extension."),
]


def configure_bank():
    msgs = []
    try:
        hs.update_bank_config(
            BANK,
            reflect_mission=MISSION,
            disposition_skepticism=4,
            disposition_literalism=3,
            disposition_empathy=2,
        )
        msgs.append("Mission and disposition set.")
    except Exception as e:
        msgs.append(f"Mission/disposition not set: {e}")
    for name, content in DIRECTIVES:
        try:
            hs.create_directive(bank_id=BANK, name=name, content=content)
            msgs.append(f"Directive added: {name}")
        except Exception as e:
            msgs.append(f"Directive '{name}' not added: {e}")
    return msgs


def reflect_assess(vendor: str, case: str):
    query = (
        f"Vendor: {vendor}. New case: {case}\n"
        "Assess this case using the vendor's history. Reply with:\n"
        "1. Risk level: Low, Medium, High or Critical\n"
        "2. Key reasons (2-4 bullets citing specific history)\n"
        "3. Recommended actions (2-4 bullets)"
    )
    resp = hs.reflect(bank_id=BANK, query=query, budget="mid", include_facts=True)
    mems = []
    based_on = getattr(resp, "based_on", None)
    if based_on is not None and getattr(based_on, "memories", None):
        mems = [m.text for m in based_on.memories]
    return resp.text, mems


# ---------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------
with st.sidebar:
    st.header("Memory controls")
    use_memory = st.toggle("Use Hindsight memory", value=True)
    st.caption("Turn this off to see the generic agent. Turn it on to see the agent with memory.")
    st.divider()
    with st.expander("⚙️ Setup", expanded=False):
        if st.button("Load vendor history", use_container_width=True):
            with st.spinner("Storing vendor history in Hindsight..."):
                try:
                    for vendor, events in SEED.items():
                        hs.retain(bank_id=BANK, content=f"Vendor: {vendor}\n" + "\n".join(events))
                    st.success("Seed memory stored. Wait about 20 seconds before the first review.")
                except Exception as e:
                    st.error(f"Could not store memory: {e}")
        if st.button("Configure agent", use_container_width=True):
            with st.spinner("Configuring bank..."):
                for line in configure_bank():
                    st.write("• " + line)

# ---------------------------------------------------------------
# Main page
# ---------------------------------------------------------------
st.markdown(
    """
<div class="hero">
  <h1>🛡️ Vendor Risk Memory Agent</h1>
  <p>A third-party risk agent that remembers every vendor's assessments, findings,
  payment behavior and your past decisions, so it gets sharper with every review.</p>
  <span class="pill">🧠 Powered by Hindsight memory</span>
  <span class="pill">⚡ Groq LLM</span>
  <span class="pill">📈 Learns from your decisions</span>
</div>
""",
    unsafe_allow_html=True,
)

col1, col2 = st.columns([1, 1])

with col1:
    with st.container(border=True):
        st.subheader("📋 New case")
        vendor = st.selectbox("Vendor", list(SEED.keys()))
        scenario = st.selectbox("Example case", list(SCENARIOS.keys()))
        case = st.text_area("New case to review", value=SCENARIOS[scenario], height=110)
        run = st.button("Review this case", type="primary")

if run:
    try:
        engine = "none"
        memories = []
        with st.spinner("Analyzing..."):
            if use_memory:
                try:
                    answer, memories = reflect_assess(vendor, case)
                    engine = "reflect"
                    if not memories:
                        memories = recall_memories(vendor, case)
                except Exception as e:
                    st.warning(f"Reflect failed ({e}). Falling back to recall + Groq.")
                    memories = recall_memories(vendor, case)
                    answer = ask_llm(vendor, case, memories)
                    engine = "recall"
            else:
                answer = ask_llm(vendor, case, [])
        st.session_state["last"] = {
            "vendor": vendor,
            "case": case,
            "answer": answer,
            "memories": memories,
            "used_memory": use_memory,
            "engine": engine,
        }
    except Exception as e:
        st.error(f"Something went wrong: {e}")

last = st.session_state.get("last")

with col2:
    if last:
        with st.container(border=True):
            st.subheader("🔍 Assessment")
            level = risk_level(last["answer"])
            badge_text = f"● {level.upper()} RISK" if level else "● RISK LEVEL"
            if last["used_memory"]:
                how = "Hindsight reflect" if last.get("engine") == "reflect" else "recall + Groq"
                tag = f"🧠 Memory ON · {how} · {len(last['memories'])} memories used"
            else:
                tag = "Memory OFF · generic answer"
            st.markdown(
                f'<span class="badge badge-{level or "unknown"}">{badge_text}</span>'
                f'<span class="tag">{tag}</span>',
                unsafe_allow_html=True,
            )
            st.markdown(last["answer"])
    else:
        with st.container(border=True):
            st.subheader("🔍 Assessment")
            st.caption("Pick a vendor and click 'Review this case'. Try it with memory off, then on.")

if last:
    st.divider()
    left, right = st.columns([1, 1])
    with left:
        st.subheader("🧠 What Hindsight recalled")
        if last["used_memory"] and last["memories"]:
            for m in last["memories"]:
                safe = html.escape(m).replace("\n", "<br>")
                st.markdown(f'<div class="mem">{safe}</div>', unsafe_allow_html=True)
        elif last["used_memory"]:
            st.warning("Nothing recalled. Did you click 'Load seed memory' and wait a little?")
        else:
            st.caption("Memory is off, so nothing was recalled.")
    with right:
        st.subheader("Your decision (the agent learns from it)")
        note = st.text_input("Reason (optional)")
        c1, c2, c3 = st.columns(3)
        verdict = None
        if c1.button("✅ Approve"):
            verdict = "APPROVED"
        if c2.button("⚠️ Escalate"):
            verdict = "ESCALATED"
        if c3.button("⛔ Reject"):
            verdict = "REJECTED"
        if verdict:
            try:
                hs.retain(
                    bank_id=BANK,
                    content=(
                        f"Vendor: {last['vendor']}\n"
                        f"{date.today().isoformat()}: Analyst decision on case '{last['case']}': {verdict}. "
                        f"Reason: {note or 'not given'}."
                    ),
                )
                st.success(f"Decision saved to memory: {verdict}. Review the same vendor again in a few seconds to see it used.")
            except Exception as e:
                st.error(f"Could not save decision: {e}")


st.divider()
st.subheader("🔭 What Hindsight has learned about this vendor")
st.caption("Observations are beliefs Hindsight consolidates from many facts. They update as you add decisions.")
if st.button("Show learned observations"):
    try:
        res = hs.recall(
            bank_id=BANK,
            query=f"patterns and beliefs about {vendor}",
            types=["observation"],
        )
        obs = [r.text for r in res.results]
        if obs:
            for o in obs[:6]:
                safe = html.escape(o).replace("\n", "<br>")
                st.markdown(f'<div class="mem">{safe}</div>', unsafe_allow_html=True)
        else:
            st.info("No observations yet. Hindsight builds them in the background after memories are stored. Try again in a minute.")
    except Exception as e:
        st.error(f"Could not load observations: {e}")
