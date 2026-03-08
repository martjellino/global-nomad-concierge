# 🌍 Global Nomad Travel Concierge

A high-performance, premium FastAPI-based AI Agent tailored for the modern digital nomad. This application intelligently orchestrates specialized tools to provide weather insights, living cost analysis, and local "hidden gem" discoveries through a stunning conversational interface.

---

## 🚀 Vision & Study Case

**The Global Nomad Problem**: Digital nomads often struggle with fragmented information when choosing their next hub—toggling between weather apps, cost-of-living databases, and travel blogs.

**The AI Solution**: This project centralizes these dimensions into a single intelligent agent. By leveraging **LLM Function Calling**, the agent doesn't just "chat"—it takes action by querying specific data tools based on the user's intent.

---

## ✨ Key Features

### 🤖 Intelligent Agent Core
- **Agentic Workflow**: Powered by **LangChain**, the system utilizes the `OpenAIFunctionsAgent` to dynamically decide which tool to call based on the user's query.
- **Context Awareness**: The agent maintains a reasoning loop, ensuring it provides cohesive answers even when multiple tools are required (e.g., checking both weather and costs for a destination).

### 🛠️ Specialized Toolset
- **Weather Engine**: Simulates real-time meteorological data for tropical and urban hubs.
- **Living Cost AI**: Provides granular monthly budget estimates, covering rent, dining, and workspace costs tailored for digital nomads.
- **Hidden Gems Search**: Leverages a curated knowledge base of off-the-beaten-path activities and locations.

### 🎨 Premium UI/UX Architecture
- **Glassmorphism Design**: A sleek, translucent interface built with vanilla CSS, utilizing `backdrop-filter` and radial gradients for a "premium" feel.
- **Safe Markdown Rendering**: Integrated **Marked.js** for rich text formatting (bold, lists, links) combined with **DOMPurify** for rigorous XSS sanitization.
- **Micro-Animations**: Custom CSS keyframes for message entry (`messageAppear`) and a refined pulsing typing indicator for a responsive, "alive" experience.

---

## 💻 Tech Stack

- **Backend**: Python 3.12+, FastAPI, Uvicorn (ASGI)
- **AI Framework**: LangChain, OpenAI GPT-4o
- **Frontend**: Vanilla HTML5/CSS3, JavaScript (ES6+), Marked.js, DOMPurify
- **DevOps**: `uv` (Fast dependency management), `Makefile` automation

---

## 🛠️ Getting Started

### 1. Prerequisites
- [uv](https://github.com/astral-sh/uv) - A high-speed Python package and project manager.
- OpenAI API Key.

### 2. Setup
```bash
# Clone and enter the project
git clone <repo-url>
cd <repo-name>

# Setup environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 3. Execution
```bash
# Install dependencies
make install

# Start the engine
make run
```
The application will be live at: `http://localhost:8000`

---

## 📂 Project Architecture

```text
├── agent.py         # LLM & LangChain orchestration
├── main.py          # FastAPI routes & static file serving
├── tools.py         # Custom Python logic for agent capabilities
├── static/
│   └── index.html   # Premium Glassmorphic Frontend
├── Makefile         # Developer productivity scripts
└── pyproject.toml   # Project manifest & uv metadata
```
