# 🛠️ **AI Code Generator**

**AI Code Generator** is a fully automated, multi-agent coding system built using **LangGraph**.
It behaves like a real software engineering team — taking a natural language request and converting it into a complete, production-ready project **file by file**.

This project demonstrates end-to-end GenAI engineering, multi-agent orchestration, automatic file generation, and real developer workflows.

---

## 🏗️ **Architecture Overview**

Your system consists of three powerful agents:

* **Planner Agent** – Understands the user prompt and generates a structured, step-by-step execution plan.
* **Architect Agent** – Converts the plan into technical tasks, defining what each file or component should contain.
* **Coder Agent** – Writes actual code, creates folders, updates files, and implements the full project automatically.


---

## 🚀 Getting Started

### **Prerequisites**

Before running the project, ensure the following tools and keys are ready:

* **uv** (Python environment manager)
  Install from: [https://docs.astral.sh/uv/getting-started/installation/](https://docs.astral.sh/uv/getting-started/installation/)
* **Groq API Key**
  Create your key: [https://console.groq.com/keys](https://console.groq.com/keys)
* **Python 3.10+**

---

## ⚙️ **Installation & Setup**

Follow these steps to run the project locally:

### 1️⃣ Create and activate a virtual environment

```bash
uv venv
source .venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
uv pip install -r pyproject.toml
```

### 3️⃣ Configure environment variables

* Create a `.env` file
* Copy the values from `.sample_env`
* Add your GROQ API key and other required variables

### 4️⃣ Start the application

```bash
python main.py
```

Your AI coding assistant is now ready to generate full applications from plain English instructions.

---

## 🧪 Example Prompts

Try these sample prompts to test the system:

* “Build a **to-do list app** using HTML, CSS, and JavaScript.”
* “Generate a **simple calculator web app**.”
* “Create a **FastAPI blog API** with SQLite and CRUD operations.”
* “Build a **Python Flask REST API** with JWT authentication.”

---

## 📂 Output

The system automatically generates:

* Folder structure
* Backend / frontend code
* Config files
* Documentation
* Modular, readable code

Everything is built just like a real developer would do it.

---

## 📝 License

This project is for educational and research purposes.

---


