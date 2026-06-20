import streamlit as st
import pandas as pd
import json
import re
from datetime import datetime

st.set_page_config(
    page_title="OpsNarrator",
    page_icon="📊",
    layout="wide"
)

st.title("📊 OpsNarrator")
st.subheader("AI Operations Reporting Agent")

st.markdown("""
Paste operational metrics, incident logs, SLA reports, change records, or JSON data.
OpsNarrator will generate audience-specific operational reports.
""")

raw_data = st.text_area(
    "Paste Operational Data",
    height=300,
    placeholder="""
{
  "overall_availability_percent": 99.92,
  "incidents_count": 8,
  "MTTR_average": "42 minutes",
  "top_recurring_issue_category": "Database Connectivity",
  "events": [
    {
      "title": "Database Outage",
      "severity": "High",
      "cause": "Connection pool exhaustion",
      "affected_users": "Customer Portal",
      "resolution": "Restarted database cluster",
      "prevention": "Connection limit monitoring"
    }
  ]
}
"""
)

generate = st.button("Generate Report")


def parse_input(text):
    try:
        return json.loads(text)
    except:
        return None


def operational_health(availability, incidents):
    if availability >= 99.9 and incidents <= 5:
        return "GREEN", "Systems remained highly stable with minimal operational disruption."
    elif availability >= 99:
        return "AMBER", "Service remained available but recurring incidents require attention."
    else:
        return "RED", "Service stability fell below expectations and immediate corrective actions are required."


if generate:

    data = parse_input(raw_data)

    if not data:
        st.error("Please provide valid JSON data.")
        st.stop()

    availability = data.get("overall_availability_percent", "N/A")
    incidents = data.get("incidents_count", "N/A")
    mttr = data.get("MTTR_average", "N/A")
    recurring = data.get("top_recurring_issue_category", "Unknown")

    events = data.get("events", [])

    st.header("Top 3 Operational Events")

    if events:
        top_events = events[:3]

        for idx, event in enumerate(top_events, start=1):
            st.subheader(f"Event {idx}: {event.get('title','Unnamed Event')}")

            st.markdown(f"""
**What happened?**

{event.get('title','N/A')} occurred.

**Why it happened?**

{event.get('cause','Unknown cause')}.

**Who was affected?**

{event.get('affected_users','Not specified')}.

**How was it resolved?**

{event.get('resolution','Not specified')}.

**Prevention Measures**

{event.get('prevention','Not specified')}.
""")

    else:
        st.info("No event data found.")

    st.header("SLA Performance Summary")

    sla_df = pd.DataFrame(
        {
            "Metric": [
                "Overall Availability %",
                "Incident Count",
                "Average MTTR",
                "Top Recurring Issue"
            ],
            "Value": [
                availability,
                incidents,
                mttr,
                recurring
            ]
        }
    )

    st.table(sla_df)

    st.header("ENGINEERING REPORT")

    engineering_report = f"""
Operational availability reached {availability}% during the reporting period.

A total of {incidents} incidents were recorded with an average Mean Time To Resolution (MTTR) of {mttr}.

The most frequently recurring issue category was '{recurring}'.

Technical investigation indicates recurring operational pressure around this category and should remain a priority for root cause analysis.

Primary remediation activities focused on incident containment, service restoration, monitoring enhancements, and preventive controls.
"""

    st.write(engineering_report)

    st.header("MANAGEMENT REPORT")

    management_report = f"""
Service performance remained at {availability}% availability.

Teams responded to {incidents} operational incidents and maintained an average restoration time of {mttr}.

The most common issue area was '{recurring}', indicating an opportunity to reduce repeat disruptions through targeted improvements.

Overall team responsiveness was effective, and current trends suggest service reliability remains stable, though proactive action is recommended in recurring problem areas.
"""

    st.write(management_report)

    st.header("EXECUTIVE REPORT")

    executive_report = f"""
Operational performance remained at {availability}% service availability during the reporting period. A total of {incidents} incidents were managed with an average restoration time of {mttr}.

The most significant operational risk continues to be recurring issues related to {recurring}. While service impact remained controlled, repeated occurrences could increase operational costs and customer disruption if left unaddressed.

Confidence level is HIGH that current mitigation actions will maintain service stability, provided preventive improvements are implemented within the next reporting cycle.
"""

    st.write(executive_report)

    st.header("Emerging Trends (Next 30 Days)")

    trends = [
        f"Increased monitoring around {recurring}.",
        "Review capacity thresholds and growth forecasts.",
        "Conduct root cause elimination workshops.",
        "Validate disaster recovery and failover procedures.",
        "Expand automated alerting and preventive controls."
    ]

    for trend in trends:
        st.write(f"• {trend}")

    st.header("Operational Health")

    status, justification = operational_health(
        float(availability),
        int(incidents)
    )

    if status == "GREEN":
        st.success(f"{status} - {justification}")

    elif status == "AMBER":
        st.warning(f"{status} - {justification}")

    else:
        st.error(f"{status} - {justification}")

    st.download_button(
        "Download Report",
        data=f"""
OPSNARRATOR REPORT
Generated: {datetime.now()}

Availability: {availability}
Incidents: {incidents}
MTTR: {mttr}
Recurring Issue: {recurring}
""",
        file_name="ops_report.txt"
    )