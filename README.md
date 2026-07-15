# 📊 AI-Data-Analyst-Agent

<div align="center">

# 🤖 AI-Powered Data Analyst Assistant

An intelligent data analysis assistant that allows users to interact with datasets using **natural language queries**.

Instead of writing complex Python code or SQL queries, users can simply upload a CSV file and ask questions. The AI agent analyzes the dataset and generates meaningful insights using Large Language Models.

Built with **PandasAI, LLMs, Python, and Streamlit**.

<br>

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![PandasAI](https://img.shields.io/badge/PandasAI-AI%20Analytics-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-red?logo=streamlit)
![LLM](https://img.shields.io/badge/LLM-Powered-purple)
![Data Analytics](https://img.shields.io/badge/Data-Analytics-orange)

</div>

---

# 🌟 Overview

Traditional data analysis requires knowledge of programming languages, SQL, and visualization tools.

**AI-Data-Analyst-Agent** simplifies this process by allowing users to communicate with their data naturally.

Users can:

* Upload CSV datasets
* Ask analytical questions in plain English
* Generate automated insights
* Explore patterns and relationships
* Perform data-driven analysis without writing code

Example:

```
Dataset:
sales_data.csv


User:
"What product generated the highest revenue?"


AI:
Analyzes the dataset and provides the answer.
```

---

# ✨ Features

## 📂 Dataset Upload

Users can upload their own CSV files and instantly start interacting with their data.

Supported use cases:

* Sales analysis
* Financial datasets
* Healthcare datasets
* Customer analytics
* Business intelligence

---

## 🧠 Natural Language Data Analysis

Ask questions like:

```
"What is the average value of this column?"

"Find the highest performing category"

"Show trends in the dataset"

"Which feature has the strongest relationship?"
```

The AI converts user questions into data analysis operations.

---

## 📊 Automated Insights

The assistant can perform:

* Statistical analysis
* Data exploration
* Aggregations
* Pattern discovery
* Dataset understanding

---

## 🔌 Multiple LLM Support

The system supports different AI models:

### OpenAI Models

* GPT-based models
* Cloud-based reasoning

### HuggingFace Models

* Open-source language models

### Ollama Models

* Local LLM execution

---

# 🏗️ System Workflow

```
              User

               ↓

        Upload CSV Dataset

               ↓

        Data Processing

               ↓

          PandasAI Agent

               ↓

        Large Language Model

               ↓

        Generated Analysis

               ↓

             Response
```

---

# 🧩 How It Works

## 1. Data Input

The user uploads a CSV file through the Streamlit interface.

## 2. AI Processing

PandasAI connects the dataset with an LLM and understands user queries.

## 3. Query Understanding

The AI converts natural language questions into analytical operations.

## 4. Result Generation

The system returns meaningful insights and explanations.

---

# 🛠️ Technology Stack

| Technology  | Purpose                   |
| ----------- | ------------------------- |
| Python      | Core programming language |
| Streamlit   | Interactive web interface |
| Pandas      | Data manipulation         |
| PandasAI    | AI-powered data analysis  |
| OpenAI API  | LLM reasoning             |
| HuggingFace | Alternative LLM provider  |
| Ollama      | Local AI models           |
| Matplotlib  | Data visualization        |

---

# 📂 Project Structure

```
AI-Data-Analyst-Agent

│
├── app.py
│
├── pandaAi.py
│
├── data/
│   └── Sample datasets
│
├── screenshots/
│
├── requirements.txt
│
├── .env.example
│
├── .gitignore
│
└── README.md
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/InshalZafar/AI-Data-Analyst-Agent.git
```

Navigate:

```bash
cd AI-Data-Analyst-Agent
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Setup

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

Never upload your real API keys to GitHub.

---

# ▶️ Run Application

Start Streamlit:

```bash
streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

# 📚 Learning Outcomes

Through this project, I explored:

✅ Generative AI applications
✅ LLM integration with data workflows
✅ Natural language querying
✅ AI-assisted analytics
✅ Building intelligent data assistants
✅ Streamlit AI application development

---

# 🔮 Future Improvements

Possible enhancements:

* Add conversational memory
* Add database support
* Add automatic visualization generation
* Support multiple files simultaneously
* Add AI-generated reports
* Deploy using Docker and cloud platforms

---

# 🎯 Use Cases

## Business Intelligence

Analyze:

* Sales reports
* Customer data
* Revenue trends

## Healthcare Analytics

Analyze:

* Patient datasets
* Medical statistics
* Research data

## Finance

Analyze:

* Transactions
* Market data
* Financial reports

---

# 👨‍💻 Author

**Inshal Zafar**

AI / Machine Learning Engineer Enthusiast

---

<div align="center">

⭐ If you find this project useful, consider starring the repository!

</div>

