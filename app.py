import streamlit as st

from config.llm_config import get_groq_llm


st.set_page_config(
    page_title="AI Research Team",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 AI Research & Technical Report Team")

st.write(
    "Powered by CrewAI and Groq GPT-OSS 120B"
)

st.divider()

st.subheader("Phase 1: Groq Connection Test")

topic = st.text_area(
    "Enter a research question",
    placeholder="Explain the role of AI in CNC machining."
)

if st.button("Test Groq Connection"):

    if not topic.strip():
        st.warning("Please enter a research question.")

    else:

        try:
            api_key = st.secrets["GROQ_API_KEY"]

            llm = get_groq_llm(api_key)

            with st.spinner("Connecting to Groq..."):

                response = llm.call(
                    messages=[
                        {
                            "role": "user",
                            "content": topic
                        }
                    ]
                )

            st.success("Groq connection successful!")

            st.markdown("### AI Response")

            st.write(response)

        except Exception as e:

            st.error("Connection failed.")

            st.code(str(e))
