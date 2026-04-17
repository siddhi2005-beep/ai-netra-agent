import base64
from io import BytesIO

import requests
from PIL import Image
import streamlit as st

st.set_page_config(page_title="Netra-Agent AI Dashboard", page_icon="📡", layout="wide")

# Navigation Sidebar
with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>📡 Netra-Agent</h2>", unsafe_allow_html=True)
    st.caption("<div style='text-align: center;'>Infrastructure Monitoring Node</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 📊 Navigation")
    st.radio("Options", ["Live Dashboard", "Alert History", "Node Activity", "Settings"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown("### 🟢 Node Status")
    st.markdown("**API Server:** `Online`")
    st.markdown("**GPU Cluster:** `Allocated`")
    st.markdown("**Model Version:** `v1.4.2-crackdet`")

st.title("🏗️ AI Infrastructure Monitoring Console")
st.caption("Real-time structural integrity automated telemetry and vision analysis system.")

# Key Performance Indicators (KPIs)
st.markdown("### 📈 Fleet Telemetry")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric(label="Total Scans", value="1,248", delta="12 today", delta_color="normal")
kpi2.metric(label="Critical Anomalies", value="5", delta="-2 since yesterday", delta_color="inverse")
kpi3.metric(label="Node Uptime", value="99.99%", delta="+0.01%", delta_color="normal")
kpi4.metric(label="Avg Inference Delay", value="1.2s", delta="-0.1s", delta_color="inverse")

st.markdown("---")
st.markdown("### 🔍 Initiate Inspection Scan")

ALERT_CONFIG = {
    "high": {
        "label": "High Risk",
        "color": "#b91c1c",
        "background": "#fee2e2",
        "border": "#fca5a5",
    },
    "medium": {
        "label": "Medium Risk",
        "color": "#a16207",
        "background": "#fef3c7",
        "border": "#fcd34d",
    },
    "low": {
        "label": "Low Risk",
        "color": "#166534",
        "background": "#dcfce7",
        "border": "#86efac",
    },
}

st.markdown(
    """
    <style>
    /* Global tweaks */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 700;
    }
    [data-testid="stSidebar"] {
        background-color: #f8fafc;
        border-right: 1px solid #e2e8f0;
    }
    .alert-card {
        padding: 1rem 1.5rem;
        border-radius: 12px;
        border: 2px solid;
        margin: 1rem 0 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }
    .alert-label {
        font-size: 0.85rem;
        font-weight: 800;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }
    .alert-text {
        font-size: 1.15rem;
        font-weight: 600;
        margin: 0;
    }
    .result-panel {
        padding: 1.2rem;
        border-radius: 12px;
        background: #ffffff;
        border: 1px solid #e2e8f0;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .result-panel:hover {
        transform: translateY(-2px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    }
    .result-panel h4 {
        margin-top: 0;
        color: #334155;
        font-weight: 700;
        font-size: 1.1rem;
        margin-bottom: 1rem;
    }
    .insight-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        border: 1px solid #bae6fd;
        box-shadow: 0 4px 6px -1px rgba(14, 165, 233, 0.1);
        margin-top: 1.5rem;
    }
    .insight-label {
        font-size: 0.85rem;
        font-weight: 800;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #0284c7;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .insight-text {
        font-size: 1.05rem;
        line-height: 1.7;
        color: #0f172a;
        margin: 0;
        font-weight: 500;
    }
    .risk-meter {
        margin: 1.5rem 0;
        padding: 1.25rem;
        border-radius: 12px;
        background: #f8fafc;
        border: 1px solid #e2e8f0;
    }
    .risk-meter-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.75rem;
        color: #334155;
        font-weight: 700;
        font-size: 1.1rem;
    }
    .risk-track {
        width: 100%;
        height: 20px;
        border-radius: 999px;
        background: #e2e8f0;
        overflow: hidden;
        border: 1px solid #cbd5e1;
        box-shadow: inset 0 2px 4px 0 rgba(0, 0, 0, 0.06);
    }
    .risk-fill {
        height: 100%;
        border-radius: 999px;
        transition: width 1s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: inset 0 -2px 4px rgba(0,0,0,0.1);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])

if file:
    original_image = Image.open(file).convert("RGB")
    progress_bar = st.progress(10, text="Uploading image to analysis API...")

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            files={"file": (file.name, file.getvalue(), file.type or "image/png")},
            timeout=30,
        )
        progress_bar.progress(70, text="Processing response...")
    except requests.RequestException:
        progress_bar.empty()
        st.error("Could not reach the API. Make sure the FastAPI server is running.")
    else:
        if response.ok:
            progress_bar.progress(100, text="Analysis complete.")
            payload = response.json()
            processed_image_bytes = base64.b64decode(payload["processed_image"])
            processed_image = Image.open(BytesIO(processed_image_bytes)).convert("RGB")
            risk_score = float(payload.get("risk_score", 0))
            alert_level = payload.get("alert_level", "low")
            explanation = payload.get("explanation", "")
            alert = ALERT_CONFIG.get(alert_level, ALERT_CONFIG["low"])
            risk_percent = min(max(risk_score, 0.0), 100.0)

            st.markdown("### 📋 Telemetry & Scan Results")
            res_col1, res_col2 = st.columns(2)
            with res_col1:
                st.markdown('<div class="result-panel">', unsafe_allow_html=True)
                st.markdown("#### 📷 Sensor Capture")
                st.image(original_image, use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            with res_col2:
                st.markdown('<div class="result-panel">', unsafe_allow_html=True)
                st.markdown("#### 🔬 AI Detection Mask")
                st.image(processed_image, use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("---")
            st.markdown("### 📊 Analysis Diagnostics")
            st.metric("Calculated Risk Level", f"{risk_score:.1f}/100")
            st.markdown(
                f"""
                <div class="risk-meter">
                    <div class="risk-meter-header">
                        <span>Risk meter</span>
                        <span>{risk_percent:.1f}%</span>
                    </div>
                    <div class="risk-track">
                        <div class="risk-fill" style="width:{risk_percent}%; background:{alert['color']};"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(
                f"""
                <div class="alert-card" style="background:{alert['background']}; border-color:{alert['border']};">
                    <div class="alert-label" style="color:{alert['color']};">{alert['label']}</div>
                    <p class="alert-text" style="color:{alert['color']};">
                        Crack detection completed. Review the highlighted regions before taking action.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if explanation:
                st.markdown(
                    f"""
                    <div class="insight-card">
                        <div class="insight-label">🤖 AI Insight Module</div>
                        <p class="insight-text">{explanation}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            st.success("Processed image generated successfully.")
        else:
            progress_bar.empty()
            try:
                detail = response.json().get("detail", "Request failed.")
            except ValueError:
                detail = "Request failed."
            st.error(detail)
