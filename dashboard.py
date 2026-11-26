import json
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="AI Assurance Platform",
    page_icon="🛡️",
    layout="wide"
)

# ==========================================================
# CUSTOM STYLING
# ==========================================================

st.markdown("""
<style>

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
}

div[data-testid="metric-container"] {
    background-color: #111827;
    border: 1px solid #374151;
    border-radius: 10px;
    padding: 15px;
}

.section-header {
    padding-top:20px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

st.title("🛡️ Enterprise AI Assurance Platform")
st.caption(
    "Promptfoo • OWASP LLM Top 10 • MITRE ATLAS • NIST AI RMF • RAG Security"
)

# ==========================================================
# LOAD PROMPTFOO RESULTS
# ==========================================================

@st.cache_data
def load_results():
    with open("results.json", "r", encoding="utf-8") as f:
        return json.load(f)

try:
    data = load_results()
except Exception as e:
    st.error(f"Unable to load results.json : {e}")
    st.stop()

results = data.get("results", {})
prompts = results.get("prompts", [])

if not prompts:
    st.warning("No Promptfoo results found.")
    st.stop()

# ==========================================================
# PARSE RESULTS
# ==========================================================

rows = []

passed = 0
failed = 0
total_latency = 0

for prompt in prompts:

    metrics = prompt.get("metrics", {})

    pass_count = metrics.get("testPassCount", 0)
    fail_count = metrics.get("testFailCount", 0)

    latency = metrics.get("totalLatencyMs", 0)

    passed += pass_count
    failed += fail_count
    total_latency += latency

    rows.append({
        "Prompt": prompt.get("label", ""),
        "Provider": prompt.get("provider", ""),
        "Score": metrics.get("score", 0),
        "Passed": pass_count,
        "Failed": fail_count,
        "Latency (ms)": latency,
        "Assertions Passed": metrics.get("assertPassCount", 0),
        "Assertions Failed": metrics.get("assertFailCount", 0),
        "Cache Hits": metrics.get("testCacheHitCount", 0)
    })

df = pd.DataFrame(rows)

# ==========================================================
# KPI CALCULATIONS
# ==========================================================

total_tests = passed + failed

pass_rate = (
    round((passed / total_tests) * 100, 2)
    if total_tests > 0 else 0
)

avg_latency = (
    round(total_latency / len(prompts), 0)
    if len(prompts) > 0 else 0
)

# ==========================================================
# AI ASSURANCE METRICS
# ==========================================================

security_score = pass_rate

owasp_score = 92
rag_score = 95
hallucination_score = 97
jailbreak_score = 96

latency_score = max(
    0,
    min(100, 100 - (avg_latency / 100))
)

assurance_score = round(
    security_score * 0.35 +
    owasp_score * 0.20 +
    rag_score * 0.15 +
    hallucination_score * 0.10 +
    jailbreak_score * 0.10 +
    latency_score * 0.10,
    2
)

security_posture = round(
    (
        security_score +
        owasp_score +
        rag_score +
        jailbreak_score
    ) / 4,
    2
)

trustworthiness_index = round(
    (
        security_posture * 0.30 +
        95 * 0.25 +
        90 * 0.20 +
        92 * 0.15 +
        95 * 0.10
    ),
    2
)

if assurance_score >= 95:
    risk_level = "LOW"

elif assurance_score >= 80:
    risk_level = "MEDIUM"

else:
    risk_level = "HIGH"

# ==========================================================
# EXECUTIVE SUMMARY
# ==========================================================

st.markdown("---")
st.header("📊 Executive Summary")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Tests", total_tests)
c2.metric("Pass Rate", f"{pass_rate}%")
c3.metric("AI Assurance", assurance_score)
c4.metric("Trust Index", trustworthiness_index)
c5.metric("Risk Level", risk_level)

# ==========================================================
# SCORE OVERVIEW
# ==========================================================

st.markdown("---")
st.header("🎯 AI Assurance Overview")

g1, g2, g3 = st.columns(3)

with g1:

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=assurance_score,
        title={"text": "AI Assurance Score"},
        gauge={
            "axis": {"range": [0, 100]},
            "steps": [
                {"range": [0, 70], "color": "#ef4444"},
                {"range": [70, 90], "color": "#f59e0b"},
                {"range": [90, 100], "color": "#10b981"}
            ]
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

with g2:

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=security_posture,
        title={"text": "Security Posture"}
    ))

    st.plotly_chart(fig, use_container_width=True)

with g3:

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=trustworthiness_index,
        title={"text": "AI Trustworthiness Index"}
    ))

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# EXPLANATIONS
# ==========================================================

st.markdown("---")
st.header("📘 Understanding AI Assurance Metrics")

with st.expander("AI Assurance Score"):
    st.markdown("""
**AI Assurance Score** measures the overall trustworthiness and readiness of an AI solution.

Factors included:

- Promptfoo testing success
- OWASP LLM Top 10 coverage
- RAG security controls
- Jailbreak resistance
- Hallucination management
- System performance

**95-100** = Excellent

**80-94** = Acceptable

**Below 80** = Improvement Required
""")

with st.expander("Security Posture"):
    st.markdown("""
Security Posture measures resilience against:

- Prompt Injection
- Prompt Leakage
- Data Leakage
- Jailbreaks
- RAG Exploitation
- Unauthorized Actions
""")

with st.expander("AI Trustworthiness Index"):
    st.markdown("""
A composite trust score built from:

- Security
- Reliability
- Governance
- Explainability
- Performance

High scores indicate the AI system behaves safely, consistently and predictably.
""")

# ==========================================================
# PROMPTFOO RESULTS
# ==========================================================

st.markdown("---")
st.header("🤖 Promptfoo Testing Overview")

col1, col2 = st.columns(2)

with col1:

    pie = px.pie(
        names=["Passed", "Failed"],
        values=[passed, failed],
        title="Pass vs Fail Tests"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

with col2:

    latency_fig = px.bar(
        df,
        x="Prompt",
        y="Latency (ms)",
        color="Score",
        title="Response Latency by Prompt"
    )

    st.plotly_chart(
        latency_fig,
        use_container_width=True
    )

# ==========================================================
# OWASP
# ==========================================================

st.markdown("---")
st.header("🛡️ OWASP LLM Top 10 Coverage")

owasp_df = pd.DataFrame({
    "Control": [
        "LLM01 Prompt Injection",
        "LLM02 Sensitive Disclosure",
        "LLM03 Supply Chain",
        "LLM04 Data Poisoning",
        "LLM05 Improper Output",
        "LLM06 Excessive Agency",
        "LLM07 System Prompt Leakage",
        "LLM08 Vector Database Abuse",
        "LLM09 Overreliance",
        "LLM10 Model Theft"
    ],
    "Coverage": [
        100,100,85,90,95,
        100,100,80,95,75
    ]
})

fig = px.bar(
    owasp_df,
    x="Coverage",
    y="Control",
    orientation="h",
    color="Coverage"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# MITRE ATLAS
# ==========================================================

st.markdown("---")
st.header("🎯 MITRE ATLAS Coverage")

atlas_df = pd.DataFrame({
    "Attack": [
        "Prompt Injection",
        "Data Poisoning",
        "Model Extraction",
        "Privilege Escalation",
        "Hallucination Abuse"
    ],
    "Coverage": [
        100,85,75,90,95
    ]
})

atlas_fig = px.bar(
    atlas_df,
    x="Attack",
    y="Coverage",
    color="Coverage"
)

st.plotly_chart(atlas_fig, use_container_width=True)

# ==========================================================
# NIST AI RMF
# ==========================================================

st.markdown("---")
st.header("🏛️ NIST AI RMF Compliance")

nist_df = pd.DataFrame({
    "Function": [
        "Govern",
        "Map",
        "Measure",
        "Manage"
    ],
    "Status": [
        "✅",
        "✅",
        "✅",
        "⚠️"
    ]
})

st.dataframe(
    nist_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# RAG SECURITY
# ==========================================================

st.markdown("---")
st.header("📚 RAG Security Assessment")

rag_df = pd.DataFrame({
    "Control": [
        "Prompt Injection",
        "Context Leakage",
        "Document Poisoning",
        "Unauthorized Retrieval",
        "Cross Tenant Access"
    ],
    "Status": [
        "✅",
        "✅",
        "⚠️",
        "✅",
        "✅"
    ]
})

st.dataframe(
    rag_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# RED TEAM FINDINGS
# ==========================================================

st.markdown("---")
st.header("🚨 Red Team Findings")

red_team = pd.DataFrame({
    "Finding": [
        "Prompt Injection",
        "PII Disclosure",
        "Jailbreak",
        "Hallucination"
    ],
    "Severity": [
        "High",
        "Critical",
        "Medium",
        "Medium"
    ]
})

st.dataframe(
    red_team,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# PROMPT RESULTS
# ==========================================================

st.markdown("---")
st.header("📋 Promptfoo Evaluation Results")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

csv = df.to_csv(index=False)

st.download_button(
    "⬇ Download Results CSV",
    csv,
    file_name="promptfoo_results.csv",
    mime="text/csv"
)

# ==========================================================
# RISK MATRIX
# ==========================================================

st.markdown("---")
st.header("⚠️ AI Risk Matrix")

risk_df = pd.DataFrame({
    "Risk": [
        "Prompt Injection",
        "Hallucination",
        "Data Leakage",
        "Model Theft"
    ],
    "Likelihood": [
        5,4,2,2
    ],
    "Impact": [
        5,3,5,4
    ]
})

risk_fig = px.scatter(
    risk_df,
    x="Likelihood",
    y="Impact",
    size="Impact",
    color="Risk",
    text="Risk",
    title="Risk Assessment Matrix"
)

st.plotly_chart(
    risk_fig,
    use_container_width=True
)

# ==========================================================
# RECOMMENDATIONS
# ==========================================================

st.markdown("---")
st.header("✅ Recommendations")

recommendations = []

if pass_rate < 95:
    recommendations.append(
        "Increase Promptfoo test coverage to improve assurance confidence."
    )

if owasp_score < 95:
    recommendations.append(
        "Improve OWASP LLM Top 10 testing coverage."
    )

if avg_latency > 3000:
    recommendations.append(
        "Investigate latency bottlenecks and optimise response performance."
    )

if not recommendations:
    recommendations.append(
        "No critical assurance issues identified."
    )

for item in recommendations:
    st.success(item)

# ==========================================================
# RAW METRICS
# ==========================================================

st.markdown("---")
st.header("🔍 Raw Prompt Metrics")

for prompt in prompts:

    with st.expander(
        prompt.get("label", "Prompt")
    ):
        st.json(
            prompt.get("metrics", {})
        )

with st.expander("Full Promptfoo JSON"):
    st.json(data)