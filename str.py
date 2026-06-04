import streamlit as st
from crew_setup import run_weather_crew

st.set_page_config(
    page_title="AI Weather Intelligence",
    page_icon="🌦️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main-title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#1E88E5;
}

.sub-title {
    text-align:center;
    color:gray;
    margin-bottom:30px;
}

.agent-card {
    padding:20px;
    border-radius:15px;
    background-color:#f0f2f6;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<p class="main-title">🌦️ AI Weather Intelligence System</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">CrewAI + Gemini + Weather API</p>',
    unsafe_allow_html=True
)

# Agent Information
col1, col2 = st.columns(2)

with col1:
    st.info("""
    🤖 **Agent 1**
    
    Weather Data Analyst
    
    Responsibilities:
    - Fetch weather data
    - Validate API response
    - Extract metrics
    """)

with col2:
    st.success("""
    🧠 **Agent 2**
    
    Weather Intelligence Specialist
    
    Responsibilities:
    - Analyze weather
    - Generate insights
    - Recommend activities
    """)

st.divider()

# Search Section
location = st.text_input(
    "📍 Enter Location",
    placeholder="Hyderabad"
)

analyze = st.button(
    "🚀 Analyze Weather",
    use_container_width=True
)

if analyze:

    if location.strip() == "":
        st.warning("Please enter a location.")
    else:

        # Status
        with st.status("Executing Multi-Agent Workflow...", expanded=True) as status:

            st.write("🤖 Agent 1 fetching weather...")
            st.write("🌦️ Calling Weather API...")

            result = run_weather_crew(location)

            st.write("🧠 Agent 2 analyzing data...")
            st.write("💎 Gemini generating insights...")

            status.update(
                label="Analysis Completed",
                state="complete"
            )

        st.divider()

        # Dashboard Metrics
        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Location",
            location
        )

        c2.metric(
            "Agents",
            "2 Active"
        )

        c3.metric(
            "LLM",
            "Gemini"
        )

        c4.metric(
            "Status",
            "Success"
        )

        st.divider()

        # Tabs
        tab1, tab2 = st.tabs(
            [
                "📋 Weather Report",
                "⚙️ Agent Workflow"
            ]
        )

        with tab1:

            st.subheader(
                "Generated Weather Intelligence"
            )

            st.markdown(result)

        with tab2:

            st.markdown("""
            ### Workflow

            User Input
            ↓

            Weather Agent
            ↓

            Weather API
            ↓

            Weather Data
            ↓

            Description Agent
            ↓

            Gemini
            ↓

            Final Weather Report
            """)