# LangGraph-s-Agentic-Ai-using-NVIDIA-API
🤖 AI Desktop Agent (LangChain + NVIDIA API)

An intelligent desktop AI agent built using LangChain, LangGraph, and NVIDIA AI Endpoints that can:

📂 Organize local files

📧 Classify emails

🌐 Summarize websites

🧠 Perform multi-step reasoning using ReAct

🚀 Features
1️⃣ File Organizer

Organizes your Downloads folder

Sorts files by extension automatically

2️⃣ Email Classifier

Classifies emails as:

JOB

NEWS

OTHER

Uses NVIDIA LLM for intelligent classification

3️⃣ Website Summarizer

Takes a URL

Extracts content

Generates clean AI summary

4️⃣ Agent-Based Architecture

Built using LangGraph

Uses ReAct reasoning pattern

Tool-based modular design

🏗️ Project Structure
ai-desktop-agent/
│
├── agent/
│   ├── llm.py              # LLM configuration (NVIDIA API)
│   ├── graph.py            # Agent graph definition
│   ├── tools_file.py       # File organization tool
│   ├── tools_email.py      # Email classification tool
│   ├── tools_web.py        # Website summarization tool
│   └── __init__.py
│
├── main.py                 # Entry point
├── test_nvidia.py          # LLM testing script
├── requirements.txt
├── .env                    # API keys
└── README.md

⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/yourusername/ai-desktop-agent.git
cd ai-desktop-agent

2️⃣ Create virtual environment
python -m venv AiAgentProject
AiAgentProject\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt


If missing, install manually:

pip install langchain langgraph langchain-nvidia-ai-endpoints requests beautifulsoup4 python-dotenv

🔑 Environment Variables

Create a .env file:

NVIDIA_API_KEY=your_nvidia_api_key_here

▶️ Run the Agent
python main.py

🧪 Example Commands
Organize Downloads
Organize my downloads folder

Classify Email
Classify this email: "Congratulations! You won $10,000!"

Summarize Website
Summarize https://build.nvidia.com/models

🧠 How It Works

User gives instruction

LangGraph routes request

Agent selects appropriate tool

Tool executes task

LLM processes and returns response

The system follows the ReAct (Reasoning + Acting) framework.

🔐 Security Notes

Gmail integration requires OAuth authentication

API keys must never be committed

.env should be added to .gitignore

📌 Tech Stack

Python 3.9+

LangChain

LangGraph

NVIDIA AI Endpoints

BeautifulSoup

Requests

Google Gmail API (optional)

🔮 Future Improvements

Multi-agent architecture

Memory support

Dashboard UI

Scheduled automation

Resume analyzer

Job scraper

Autonomous task execution

👨‍💻 Author

Hari Haran C
AI / ML Enthusiast
Built using NVIDIA AI + LangChain ecosystem
