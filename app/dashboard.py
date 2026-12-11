
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from kubemind.diagnostics import diagnose_pod
from ai_engine.analyzer import analyze_pod
from app.theme import (
    inject_theme, nav, hero, section, chips, metrics, pod_table,
    source_line, diagnosis_rows,
)

st.set_page_config(
    page_title="KubeMind | Kubernetes AI Monitor",
    page_icon="☸️",
    layout="wide"
)

inject_theme()
nav()
hero()

# Sample cluster data for the dashboard
pods = [
    {
        "name": "frontend-app",
        "namespace": "default",
        "status": "Running",
        "reason": None,
        "restart_count": 0,
        "images": ["nginx:latest"],
        "node": "worker-1"
    },
    {
        "name": "payment-service",
        "namespace": "default",
        "status": "Running",
        "reason": "CrashLoopBackOff",
        "restart_count": 5,
        "images": ["payment:v1"],
        "node": "worker-2"
    },
    {
        "name": "database",
        "namespace": "default",
        "status": "Pending",
        "reason": "ImagePullBackOff",
        "restart_count": 0,
        "images": ["database:v2"],
        "node": "worker-1"
    }
]

# Summary metrics
total_pods = len(pods)
healthy_pods = sum(
    1 for pod in pods
    if diagnose_pod(
        pod["status"], pod["restart_count"], pod["reason"]
    )["issue"] == "Healthy"
)
problem_pods = total_pods - healthy_pods
total_restarts = sum(pod["restart_count"] for pod in pods)

# ---- AI troubleshooting (hero prompt panel) ----
with st.container(key="prompt"):
    st.markdown(
        '<p class="km-field-label">Select a pod to investigate</p>',
        unsafe_allow_html=True,
    )
    col_select, col_button = st.columns([3, 1.1], vertical_alignment="center")
    with col_select:
        selected_pod_name = st.selectbox(
            "Select a pod to investigate",
            [pod["name"] for pod in pods],
            label_visibility="collapsed",
        )
    with col_button:
        analyze_clicked = st.button("Analyze with AI")

    selected_pod = next(pod for pod in pods if pod["name"] == selected_pod_name)
    chips([
        selected_pod["namespace"],
        selected_pod["node"],
        selected_pod["status"],
        f"{selected_pod['restart_count']} restarts",
    ])

if analyze_clicked:
    with st.spinner("Analyzing pod..."):
        result = analyze_pod(selected_pod)

    if "warning" in result:
        st.warning(f"AI unavailable: {result['warning']}")

    with st.container(key="result"):
        source_line(result["source"])
        if isinstance(result["analysis"], dict):
            diagnosis_rows(result["analysis"])
        else:
            st.markdown(result["analysis"])

# ---- Overview ----
section("overview", "Cluster overview", "A quick read on workload health.")
metrics(total_pods, healthy_pods, problem_pods, total_restarts)

# ---- Pod monitoring ----
section("pods", "Pod monitoring", "Every pod with its detected issue and severity.")

pod_rows = []
for pod in pods:
    diagnosis = diagnose_pod(
        pod["status"], pod["restart_count"], pod["reason"]
    )
    pod_rows.append({
        "Pod Name": pod["name"],
        "Namespace": pod["namespace"],
        "Status": pod["status"],
        "Issue": diagnosis["issue"],
        "Severity": diagnosis["severity"],
        "Restarts": pod["restart_count"],
    })

pod_table(pod_rows)

st.markdown(
    '<div class="km-foot">KubeMind prototype · Sample data, not connected to a live cluster yet.</div>',
    unsafe_allow_html=True,
)
