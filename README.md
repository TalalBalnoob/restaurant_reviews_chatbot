# 🧠 Ollama LLaMA 3.2 Chat Agent

A local AI agent built with **LangChain** and **Ollama (llama3.2)**, fully containerized using **Docker & Docker Compose**.

No cloud APIs. No keys. Your machine, your model.

---

## 🚀 Tech Stack

* Python 3.12
* LangChain
* Ollama
* LLaMA 3.2
* Docker & Docker Compose

---

## 📦 Requirements

* Docker
* Docker Compose

That’s it.

---

## ▶️ Run the App

```bash
docker compose up --build
```

Verify Ollama:

```bash
curl http://localhost:11434/api/tags
```

You should see `llama3.2`.

---

## 🗂 Project Structure

```
.
├── main.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## ⚙️ How It Works

* Ollama runs in its own container
* The model (`llama3.2`) is downloaded once and cached
* The app connects to Ollama via HTTP
* No model weights inside the app image

Clean. Efficient. Correct.

---

## ❗ Common Pitfalls

* ❌ Installing Ollama inside the app container
* ❌ Re-downloading the model on every build
* ❌ Using agents when a simple chat model is enough

Yes, all of these slow things down.
