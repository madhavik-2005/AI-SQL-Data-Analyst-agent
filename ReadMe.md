# AI-Powered SQL Data Analyst Agent

An AI-powered Business Intelligence and SQL Analytics Platform that converts natural language questions into SQL queries for automated business analysis, visualization, and AI-generated insights.

Built using Python, LangChain, Ollama, SQLite, Streamlit, and Plotly.

---

# Project Overview

This project allows users to ask business questions in plain English such as:

- "Top 5 customers by sales"
- "Which country has highest revenue?"
- "Show monthly sales trend"
- "Top product lines"

The AI model automatically:
1. Understands the question
2. Generates SQL query
3. Executes query on SQLite database
4. Displays results
5. Creates visualizations
6. Generates business insights

The platform works completely locally using Ollama + Llama3 without requiring paid APIs.

---

# Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Database | SQLite |
| AI Framework | LangChain |
| Local LLM | Ollama + Llama3 |
| Visualization | Plotly |
| Data Processing | Pandas |

---

# Features

## AI SQL Generation
- Converts natural language into SQL queries
- Supports SQLite syntax
- Generates optimized SQL automatically

## Interactive Dashboard
- Real-time KPI cards
- Monthly sales trend
- Country-wise revenue analysis
- Product line distribution
- Interactive filters

## AI Business Insights
- Automatically analyzes query results
- Generates business recommendations
- Provides trend summaries

## Smart Visualization
- Automatically generates charts
- Interactive Plotly dashboards
- Dynamic graph rendering

## Data Export
- Download results as CSV
- Export analyzed datasets

## Query History
- Stores previously asked business questions
- Easy access from sidebar

## Multi-Country Filtering
- Filter dashboard data dynamically
- Country-level analytics

## Local AI Execution
- Runs fully offline
- No paid OpenAI API required
- Uses Ollama with Llama3

## Security Features
- Prevents dangerous SQL operations
- Blocks:
  - DROP
  - DELETE
  - UPDATE
  - ALTER
  - INSERT

---

# Real-Time KPIs

The dashboard includes:
- Total Sales
- Total Orders
- Average Sales
- Top Country
- Dynamic filtering metrics

---

# Example Questions

Users can ask:

```text
Top 5 customers by sales
```

```text
Which country has highest sales?
```

```text
Monthly sales trend
```

```text
Show top product lines
```

```text
Year wise revenue
```

```text
Top customers in USA
```

---

# Project Architecture

```text
User Question
      ↓
Streamlit Frontend
      ↓
LangChain
      ↓
Ollama + Llama3
      ↓
SQL Query Generation
      ↓
SQLite Database
      ↓
Query Execution
      ↓
Visualization + AI Insights
```

---

# Folder Structure

```text
sql-ai-data-analyst-agent/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sales_data.csv
│
├── database/
│   └── sales.db
│
└── utils/
    ├── db.py
    ├── llm.py
    └── prompts.py
```

---

# Installation Guide

## 1. Clone Repository

```bash
git clone <your-repo-link>
```

```bash
cd sql-ai-data-analyst-agent
```

---

## 2. Install Requirements

```bash
pip install -r requirements.txt
```

---

## 3. Install Ollama

Download and install:

https://ollama.com

---

## 4. Pull Llama3 Model

```bash
ollama pull llama3
```

---

## 5. Start Ollama Server

```bash
ollama serve
```

---

## 6. Create Database

```bash
python utils/db.py
```

---

## 7. Run Streamlit App

```bash
streamlit run app.py
```

---

# Database Information

The project uses a sales dataset containing:
- Customers
- Orders
- Product lines
- Countries
- Revenue
- Sales trends

The dataset is stored in SQLite format for fast querying.

---

# AI Prompt Engineering

Custom prompts are used to:
- Generate valid SQLite queries
- Prevent hallucinations
- Improve SQL accuracy
- Restrict unsafe SQL operations

---

# Edge Cases Handled

## Invalid SQL Queries
- Catches SQL execution errors
- Displays user-friendly error messages

## Dangerous SQL Operations
The application blocks:
- DROP
- DELETE
- UPDATE
- INSERT
- ALTER

## Empty Query Results
- Handles empty datasets gracefully

## Visualization Edge Cases
- Prevents chart crashes on invalid data
- Automatically detects numeric columns

## AI Query Validation
- SQL query sanitization
- Safe execution flow

---

# Dashboard Components

## KPI Cards
Displays:
- Total Sales
- Total Orders
- Average Sales
- Top Performing Country

## Interactive Charts
- Bar charts
- Pie charts
- Line charts

## Filters
- Country-level filtering
- Dynamic dashboard updates

---

# AI Insights Engine

The platform generates:
- Trend analysis
- Revenue insights
- Customer analysis
- Product performance summaries

using Llama3 locally.

---

# Advantages of Local LLM

## No API Cost
Runs completely free.

## Privacy
Data remains local.

## Offline Support
No internet dependency after setup.

## Faster Experimentation
Ideal for AI and analytics projects.

---

# Future Improvements

## Planned Enhancements
- Multi-table JOIN support
- PDF report generation
- Voice-based analytics
- RAG-based business assistant
- Multi-agent architecture


---

# Deployment Options

The project can be deployed using:
- Streamlit Cloud
- Render
- Hugging Face Spaces
- Docker
- AWS
- Azure

---


# Skills Demonstrated

- Generative AI
- Prompt Engineering
- SQL
- SQLite
- LangChain
- Ollama
- Llama3
- Streamlit
- Plotly
- Python
- Data Analytics
- Business Intelligence
- Dashboard Development
- AI Agents

---

# Author

Madhavi  
B.Tech CSE (AI & DS)  
IIIT Kottayam

---

# License

This project is for educational and portfolio purposes.