# Autonomous AI Data Analyst

An AI-powered data analysis application that allows users to upload CSV datasets and ask questions using natural language.

Built with **Python, LangChain, LangGraph, DuckDB, Pandas, and Streamlit**, the application uses specialized AI agents to perform data analysis, generate visualizations, discover insights, and explain results.

## 🚀 Features

- CSV dataset upload and preview.
- Natural-language data analysis.
- Automatic SQL query generation using LLMs.
- SQL execution using DuckDB.
- Python-based analysis using Pandas.
- Dynamic data visualization using Matplotlib.
- Exploratory Data Analysis (EDA).
- Automated EDA report generation.
- Data quality analysis.
- AI-generated explanations and insights.
- Out-of-scope question detection.
- Safety mechanisms and execution guardrails.
- Improved Streamlit user interface.

## 🤖 Multi-Agent Architecture

The application uses **LangGraph** to orchestrate specialized AI agents.

| Agent | Responsibility |
|---|---|
| Planner Agent | Understands questions and routes tasks to appropriate agents. |
| SQL Agent | Generates and executes SQL queries using DuckDB. |
| Python Agent | Performs statistical and analytical operations using Pandas. |
| Visualization Agent | Generates charts using Matplotlib. |
| EDA Agent | Performs exploratory data analysis and discovers insights. |
| Data Quality Analyzer | Identifies missing values, duplicates, and data quality issues. |
| Explanation Agent | Converts analytical results into understandable explanations. |
| Out-of-Scope Agent | Identifies unsupported or unrelated questions. |

## 🏗️ Architecture

```text
                 CSV Dataset
                      |
                      v
                 Data Profiler
                      |
                      v
             Data Quality Analyzer
                      |
                      v
                User Question
                      |
                      v
                Planner Agent
                      |
                      v
              Out-of-Scope Check
                      |
                      v
              LangGraph Workflow
                      |
       +--------------+--------------+
       |         |         |         |
       v         v         v         v
      SQL      Python     Viz       EDA
     Agent     Agent     Agent     Agent
       |         |         |         |
       v         v         v         v
    DuckDB    Pandas  Matplotlib  EDA Tools
       |         |         |         |
       +---------+---------+---------+
                      |
                      v
              Explanation Agent
                      |
                      v
                Final Response
                      |
                      v
                  Streamlit
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing and analysis |
| DuckDB | SQL execution |
| LangChain | LLM and tool integration |
| LangGraph | Agent orchestration |
| OpenRouter | LLM API |
| Matplotlib | Data visualization |
| Streamlit | Web interface |
| YData Profiling | Automated EDA |
| Git & GitHub | Version control |

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/Siyad19/Autonomous-Data-Analyst.git
cd Autonomous-Data-Analyst
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure API key**

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

**5. Run the application**

```bash
streamlit run app.py
```

## 📂 Project Structure

```text
Autonomous-Data-Analyst/
│
├── agents/
│   ├── data_quality_analyzer.py
│   ├── eda_agent.py
│   ├── explanation_agent.py
│   ├── out_of_scope_agent.py
│   ├── planner_agent.py
│   ├── python_agent.py
│   ├── sql_agent.py
│   └── visualize_agent.py
│
├── analyzer/
│   ├── data_profiler.py
│   └── data_quality.py
│
├── data/
│   └── duckdb_manager.py
│
├── graph/
│   ├── router.py
│   ├── state.py
│   └── workflow.py
│
├── guardrails/
│   ├── input_guardrails.py
│   ├── output_guardrails.py
│   └── tool_guardrails.py
│
├── llm/
│   └── model.py
│
├── preview/
│
├── prompts/
│   ├── eda_prompt.py
│   ├── explanation_prompt.py
│   ├── planner_prompt.py
│   ├── python_prompt.py
│   ├── quality_prompt.py
│   ├── sql_prompt.py
│   └── visualize_prompt.py
│
├── report/
│   └── eda_report.py
│
├── tools/
│   ├── eda_tools.py
│   ├── python_tools.py
│   ├── sql_tool.py
│   └── visualize_tool.py
│
├── tests/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 💬 Example Questions

```text
What is the average price?
```

```text
Which city has the highest average price?
```

```text
Show the correlation between price and sqft_living.
```

```text
Analyze this dataset and identify important insights.
```

```text
Check the quality of this dataset.
```

```text
Show the distribution of price.
```

## 📌 Development Versions

| Version | Features | Status |
|---|---|---|
| V1 | Basic Data Profiling | ✅ Completed |
| V2 | Natural Language to SQL | ✅ Completed |
| V3 | Multi-Agent Architecture | ✅ Completed |
| V4 | Advanced Agents, Automated EDA, Safety & Guardrails | ✅ Completed |

## 🔮 Future Improvements

- Automatic dashboard generation.
- Conversation memory and follow-up questions.
- Advanced anomaly detection.
- LangSmith integration.
- Agent evaluation and monitoring.
- Support for Excel and JSON datasets.

## 🖥️ Application Preview

![Preview-1](preview/Screenshot%202026-12-02%20104559.png)

![Preview-2](preview/Screenshot%202026-12-02%20104616.png)

![Preview-3](preview/Screenshot%202026-12-02%20104635.png)

![Preview-4](preview/Screenshot%202026-12-02%20104656.png)

![Preview-5](preview/Screenshot%202026-12-02%20104709.png)


## 👨‍💻 Author

**Siyad S**

[GitHub Profile](https://github.com/Siyad19)

Built as a portfolio project to explore **Agentic AI, Multi-Agent Systems, LLMs, LangChain, LangGraph, and autonomous data analysis**.
