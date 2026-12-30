
import streamlit as st
from llm.model import generate_response

st.set_page_config(
    page_title="LLM Playground",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LLM Playground")
st.caption("Experiment with prompts and explore Large Language Models.")

st.divider()

# Sidebar settings
st.sidebar.header("Model Settings")

system_instruction = st.sidebar.text_area(
    "System Instructions",
    value="You are a helpful AI assistant. Give clear and accurate answers.",
    height=150
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1
)

max_tokens = st.sidebar.slider(
    "Maximum Output Tokens",
    min_value=100,
    max_value=2048,
    value=500,
    step=100
)

json_mode = st.sidebar.checkbox(
    "Enable JSON Response Mode",
    value=False,
    help="Ask Gemini to return structured JSON output."
)

st.divider()

# Application tabs
tab1, tab2 = st.tabs([
    "Single Prompt",
    "Prompt Comparison"
])

# --------------------------------
# SINGLE PROMPT
# --------------------------------

with tab1:
    st.subheader("Enter Your Prompt")

    prompt = st.text_area(
        "What would you like to ask the AI?",
        placeholder="Explain how RAG works.",
        height=150,
        key="single_prompt"
    )

    if st.button("Generate Response", type="primary"):

        if not prompt.strip():
            st.warning("Please enter a prompt first.")

        else:
            with st.spinner("Generating AI response..."):

                try:
                    response = generate_response(
                        prompt=prompt,
                        system_instruction=system_instruction,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        json_mode=json_mode
                    )

                    st.subheader("AI Response")

                    if json_mode:
                        st.code(response, language="json")
                    else:
                        st.markdown(response)

                except Exception as error:
                    st.error(f"Something went wrong: {error}")


# --------------------------------
# PROMPT COMPARISON
# --------------------------------

with tab2:
    st.subheader("Compare Two Prompts")

    st.write(
        "Enter two prompts and compare their AI-generated responses."
    )

    col1, col2 = st.columns(2)

    with col1:
        prompt_a = st.text_area(
            "Prompt A",
            placeholder="Explain RAG in simple terms.",
            height=150,
            key="prompt_a"
        )

    with col2:
        prompt_b = st.text_area(
            "Prompt B",
            placeholder="Explain RAG with a technical example.",
            height=150,
            key="prompt_b"
        )

    if st.button("Compare Responses", type="primary"):

        if not prompt_a.strip() or not prompt_b.strip():
            st.warning("Please enter both prompts.")

        else:
            try:
                with st.spinner("Generating both responses..."):

                    response_a = generate_response(
                        prompt=prompt_a,
                        system_instruction=system_instruction,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        json_mode=json_mode
                    )

                    response_b = generate_response(
                        prompt=prompt_b,
                        system_instruction=system_instruction,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        json_mode=json_mode
                    )

                result1, result2 = st.columns(2)

                with result1:
                    st.subheader("Response A")

                    if json_mode:
                        st.code(response_a, language="json")
                    else:
                        st.markdown(response_a)

                with result2:
                    st.subheader("Response B")

                    if json_mode:
                        st.code(response_b, language="json")
                    else:
                        st.markdown(response_b)

            except Exception as error:
                st.error(f"Something went wrong: {error}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Powered by Google Gemini | Built with Python and Streamlit"
)
