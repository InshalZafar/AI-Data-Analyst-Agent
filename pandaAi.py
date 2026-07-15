
import os
import pandas as pd
from pandasai import SmartDataframe
from pandasai.llm.openai import OpenAI

# --- Configuration ---
FILE_PATH = "Breast_cancer_dataset.csv"
#OPENAI_API_KEY= 'your-api-key'
MODEL = "gpt-4o-mini"

# Read API key from environment
API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    print("❌ OPENAI_API_KEY not set. Create a .env file or export the variable.")
    print("See .env.example for required keys.")
    exit(1)

# --- Load CSV ---
try:
    try:
        df = pd.read_csv(FILE_PATH, encoding="utf-8", sep=None, engine="python")
    except UnicodeDecodeError:
        df = pd.read_csv(FILE_PATH, encoding="latin1", sep=None, engine="python")
    except pd.errors.EmptyDataError:
        print("❌ The CSV is empty or invalid.")
        exit()
except Exception as e:
    print("❌ Failed to load CSV:", e)
    exit()

# Remove unnamed junk columns
df = df.loc[:, ~df.columns.str.contains(r"^Unnamed")]

print("✅ Preview of data:")
print(df.head())

# --- Initialize LLM ---
llm = OpenAI(api_token=API_KEY, model=MODEL)
sdf = SmartDataframe(df, config={"llm": llm, "verbose": True})

# --- Ask questions ---
while True:
    query = input("\nAsk a question (or type 'exit'): ").strip()
    if query.lower() in {"exit", "quit"}:
        break
    if not query:
        continue
    try:
        answer = sdf.chat(query)
        print("👉", answer)
    except Exception as e:
        print("❌ Query failed:", e)
