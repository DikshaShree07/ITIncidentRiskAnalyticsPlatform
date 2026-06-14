import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# Load files
model = joblib.load("incident_model.pkl")
category_encoder = joblib.load("category_encoder.pkl")
priority_encoder = joblib.load("priority_encoder.pkl")
data = pd.read_csv("incident_data.csv")

# Page config
st.set_page_config(
    page_title="IT Incident Risk Analytics Platform",
    page_icon="🚨",
    layout="wide"
)

# Sidebar
with st.sidebar:
    st.title("🏢 Consulting Dashboard")

    st.markdown("""
    ### Capabilities

    ✅ Incident Risk Prediction

    ✅ SLA Monitoring

    ✅ Operational Analytics

    ✅ Business Impact Assessment

    ✅ Executive Decision Support
    """)

# Header
st.title("🚨 IT Incident Risk Analytics Platform")

st.markdown(
    "Predict critical incidents before they impact business operations."
)

st.divider()

# KPIs
critical_count = len(data[data["Critical"] == 1])

critical_pct = round(
    critical_count / len(data) * 100,
    2
)

health_score = round(
    100 - critical_pct,
    2
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Incidents",
        len(data)
    )

with col2:
    st.metric(
        "Critical Incidents",
        critical_count
    )

with col3:
    st.metric(
        "System Health %",
        health_score
    )

st.divider()

# Charts
col1, col2 = st.columns(2)

with col1:

    fig1 = px.histogram(
        data,
        x="Category",
        color="Category",
        title="Incident Distribution"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with col2:

    severity = (
        data["Critical"]
        .value_counts()
        .reset_index()
    )

    severity.columns = [
        "Severity",
        "Count"
    ]

    severity["Severity"] = severity[
        "Severity"
    ].map({
        0: "Low Risk",
        1: "Critical"
    })

    fig2 = px.pie(
        severity,
        names="Severity",
        values="Count",
        title="Incident Severity Split"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# Input Section
st.subheader("🔍 Assess New Incident")

category = st.selectbox(
    "Incident Category",
    [
        "Network",
        "Database",
        "Software",
        "Hardware",
        "Security"
    ]
)

priority = st.selectbox(
    "Priority",
    [
        "Low",
        "Medium",
        "High"
    ]
)

response_time = st.slider(
    "Response Time (Minutes)",
    1,
    120,
    30
)

resolution_time = st.slider(
    "Resolution Time (Minutes)",
    1,
    600,
    120
)

affected_users = st.slider(
    "Affected Users",
    1,
    5000,
    100
)

# Risk score
risk_score = (
    affected_users / 5000 +
    response_time / 120 +
    resolution_time / 600
)

risk_percent = min(
    int(risk_score * 33),
    100
)

st.subheader("Business Impact Score")

st.progress(risk_percent)

st.write(
    f"Estimated Risk Score: {risk_percent}%"
)

# Prediction
if st.button("Predict Incident Risk"):

    sample = pd.DataFrame({
        "Category": [
            category_encoder.transform(
                [category]
            )[0]
        ],
        "Priority": [
            priority_encoder.transform(
                [priority]
            )[0]
        ],
        "Response_Time": [
            response_time
        ],
        "Resolution_Time": [
            resolution_time
        ],
        "Affected_Users": [
            affected_users
        ]
    })

    prediction = model.predict(sample)[0]

    st.divider()

    if prediction == 1:

        st.error(
            "🔴 CRITICAL INCIDENT DETECTED"
        )

        st.markdown("""
### Business Impact

- Potential SLA breach
- Service disruption risk
- Customer dissatisfaction
- Increased operational cost

### Recommended Actions

1. Escalate immediately
2. Notify stakeholders
3. Assign senior support resources
4. Increase monitoring
5. Activate incident response process
        """)

    else:

        st.success(
            "🟢 LOW RISK INCIDENT"
        )

        st.markdown("""
### Recommended Actions

1. Follow standard workflow
2. Continue monitoring
3. No escalation required
        """)

st.divider()

st.caption(
    "Built with Python, Streamlit, Scikit-Learn, Plotly and Predictive Analytics"
)