import streamlit as st

st.set_page_config(
    page_title="Engineering Triage Copilot",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Engineering Triage Copilot")

st.subheader("AI-Powered Engineering Intelligence")

st.write(
    "Accelerate engineering defect triage and incident "
    "analysis for mobile video surveillance applications."
)

st.info("Prototype | Synthetic demonstration data only")

tab1, tab2 = st.tabs([
    "📷 Visual QA Analyzer",
    "📋 Incident Analyzer"
])

with tab1:
    st.header("Visual QA Analyzer")
    st.write("Upload a mobile application screenshot.")

    screenshot = st.file_uploader(
        "Upload screenshot",
        type=["png", "jpg", "jpeg"]
    )

    if screenshot is not None:
        st.image(screenshot, width=350)

with tab2:
    st.header("Incident Analyzer")
    st.write("Analyze engineering logs and technical failures.")

    logs = st.text_area(
        "Paste your engineering logs here",
        height=250
    )

    if logs:
        st.success("Engineering logs received successfully.")

st.divider()

st.caption(
    "AI-assisted engineering triage | Human validation required"
)
