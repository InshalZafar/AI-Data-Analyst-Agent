import streamlit as st
import pandas as pd
import traceback

from pandasai import SmartDataframe, config

# Providers (install extras if needed)
from pandasai_openai import OpenAI
try:
    from pandasai_huggingface import HuggingFaceLLM
except ImportError:
    HuggingFaceLLM = None
try:
    from pandasai_ollama import Ollama
except ImportError:
    Ollama = None

st.set_page_config(page_title="CSV Q&A", layout="wide")

# ---------- tiny logger ----------
if "logs" not in st.session_state:
    st.session_state.logs = []

def log(msg):
    st.session_state.logs.append(msg)
    print(msg)

st.title("CSV Q&A")

file = st.file_uploader("Upload CSV file", type=["csv"])

# Sidebar controls
provider = st.sidebar.selectbox("Choose LLM Provider", ["OpenAI", "HuggingFace", "Ollama"])

api_key = None
model = None

if provider == "OpenAI":
    api_key = st.sidebar.text_input("Enter your OpenAI API Key", type="password")
    model = st.sidebar.selectbox("Model", ["gpt-3.5-turbo", "gpt-4o-mini", "gpt-4o"])
elif provider == "HuggingFace":
    if HuggingFaceLLM is None:
        st.sidebar.error("`pandasai-huggingface` not installed. Run: pip install pandasai[huggingface]")
    else:
        model = st.sidebar.text_input("HF model (e.g. meta-llama/Llama-2-7b-chat-hf)")
elif provider == "Ollama":
    if Ollama is None:
        st.sidebar.error("`pandasai-ollama` not installed. Run: pip install pandasai[ollama]")
    else:
        model = st.sidebar.text_input("Ollama model (e.g. mistral, llama2, gemma)")

show_verbose = st.sidebar.checkbox("Verbose (PandasAI)", value=False)
max_preview_rows = st.sidebar.number_input("Preview rows", 5, 100, 20)

if file and (api_key or provider in ["HuggingFace", "Ollama"]):
    try:
        st.info("Loading CSV…")
        file.seek(0)
        try:
            log("Trying UTF-8 autodetect sep")
            df = pd.read_csv(file, encoding="utf-8", sep=None, engine="python", on_bad_lines="skip")
        except UnicodeDecodeError:
            file.seek(0)
            log("UTF-8 failed, trying latin1")
            df = pd.read_csv(file, encoding="latin1", sep=None, engine="python", on_bad_lines="skip")
        except pd.errors.EmptyDataError:
            st.error("The uploaded CSV seems to be empty or invalid.")
            st.stop()

        st.success("CSV loaded.")
        st.write("Preview of data:")
        st.dataframe(df.head(max_preview_rows))

        # ---------- init LLM ----------
        try:
            if provider == "OpenAI":
                log(f"Initializing OpenAI LLM with model={model}")
                llm = OpenAI(api_token=api_key, model=model)

            elif provider == "HuggingFace" and HuggingFaceLLM:
                log(f"Initializing HuggingFace LLM with model={model}")
                llm = HuggingFaceLLM(api_token=None, model=model)

            elif provider == "Ollama" and Ollama:
                log(f"Initializing Ollama LLM with model={model}")
                llm = Ollama(model=model)

            else:
                st.error("Provider not available or missing dependency.")
                st.stop()

            config.set({"llm": llm, "verbose": show_verbose})
        except Exception:
            st.error("Failed to initialize the LLM.")
            st.code("".join(traceback.format_exc()))
            st.stop()

        # ---------- SmartDataframe wrapper ----------
        try:
            log("Creating SmartDataframe")
            sdf = SmartDataframe(df, config={"llm": llm, "verbose": show_verbose})
        except Exception:
            st.error("Failed to create SmartDataframe.")
            st.code("".join(traceback.format_exc()))
            st.stop()

        # ---------- user query ----------
        query = st.text_input("Ask a question about your data")
        if query:
            with st.spinner("Thinking..."):
                try:
                    log(f"Running query: {query}")
                    answer = sdf.chat(query)   # ✅ fixed
                    st.success(answer)
                except Exception:
                    st.error("Query failed.")
                    st.code("".join(traceback.format_exc()))

    except Exception:
        st.error("Unexpected error.")
        st.code("".join(traceback.format_exc()))

elif provider == "OpenAI" and not api_key:
    st.warning("Please enter your OpenAI API Key in the sidebar.")

# ---------- Debug panel ----------
with st.expander("Debug log"):
    st.write("\n".join(st.session_state.logs) or "(no logs yet)")

st.caption("💡 Tip: Keep questions focused (columns/rows/filters) to reduce tokens and cost.")
