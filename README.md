# 🤖 Multi-Agent AI System

A modular **Multi-Agent AI System** where multiple intelligent agents collaborate to perform tasks like searching, reading, and processing information — all through an interactive web interface.


---

## 🌐 Deployment

This project is successfully deployed on Render as a live web application.

* 🔗 Live App: https://multi-agent-ai-system-5gae.onrender.com/
* ⚙️ Hosted using: Render Web Service
* 📦 Deployment Type: Streamlit App

---

## 🚀 Overview

This project demonstrates how multiple AI agents can work together in a pipeline to solve complex user queries.

* 🔍 **Search Agent** → Fetches relevant information
* 📖 **Reader Agent** → Processes and summarizes content
* 🧰 **Tools Layer** → Provides reusable utilities
* 🔗 **Pipeline** → Connects and orchestrates agents
* 🎨 **Streamlit UI** → User-friendly interface

---

## 🏗️ Project Structure

```bash
Multi_Agent_System/
│
├── app.py          # Streamlit UI (Frontend)
├── pipeline.py     # Agent orchestration logic
├── agent.py        # Agent definitions (Search, Reader)
├── tools.py        # Utility/helper functions
├── .env            # Environment variables (ignored)
├── .gitignore      # Ignored files config
└── README.md       # Documentation
```

---

## ⚙️ How It Works

1. User enters a query via the **Streamlit UI (`app.py`)**
2. Input is passed to the **pipeline (`pipeline.py`)**
3. Pipeline triggers:

   * 🔍 Search Agent → Retrieves data
   * 📖 Reader Agent → Processes & summarizes
4. Agents use functions from **tools (`tools.py`)**
5. Final response is displayed in the UI

---

## 🧠 Key Features

* Multi-agent architecture
* Clean and modular code structure
* Real-time AI responses
* Streamlit-based UI
* Easily extendable with new agents

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **LLM APIs (Gemini / others)**
* **LangChain (if used)**
* **Web scraping tools (BeautifulSoup, Requests)**

---

## 🔐 Environment Variables

Create a `.env` file for local development:

```env
GOOGLE_API_KEY=your_api_key_here
```

> ⚠️ Do NOT commit `.env` to GitHub

---

## ▶️ Run Locally

### 1. Clone the repo

```bash
git clone https://github.com/your-username/your-repo.git
cd Multi_Agent_System
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

### 3. Activate environment

**Windows**

```bash
.venv\Scripts\activate
```

**Mac/Linux**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the app

```bash
streamlit run app.py
```

---

## 📸 Live App Preview

👉 Visit the deployed app here:
🔗 https://multi-agent-ai-system-5gae.onrender.com/

---

## 🚧 Future Improvements

* Add memory-enabled agents
* Integrate vector databases (Chroma / FAISS)
* Add more specialized agents
* Improve UI/UX
* Add authentication system

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork and improve the project.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Ashish Jadhav**
Aspiring AI Engineer | ML Engineer 🚀

---
