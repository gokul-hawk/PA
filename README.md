# 🎙️ Zoro Voice Assistant
> **A private, local, and powerful AI assistant.**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-Integration-green?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Mistral%3A7b-orange?style=for-the-badge)

**Zoro** is a local, privacy-focused voice assistant that uses LangChain and Ollama (running `mistral:7b`) to perform system tasks and answer questions. It features wake word detection, continuous conversation during active sessions, and direct integration with your operating system.

---

## ✨ Features

- **👂 Wake Word Activation**  
  Starts listening when you say **"Zoro"**.
  
- **💬 Continuous Conversation**  
  Keeps listening after the wake word until you say *"finish"*, *"exit"*, or *"bye"*.
  
- **🔒 Local & Private**  
  Powered by `mistral:7b` via Ollama for full offline capability and privacy.
  
- **🛠️ System Tools**  
  - 🕒 **Time**: Get the current time.
  - 🖥️ **System Info**: Check RAM and CPU usage.
  - 📂 **Files**: Open files/folders and create documents.
  
- **🧠 General Knowledge**  
  Answers any question using the LLM's broad internal knowledge.

---

## 📋 Requirements

- **Python 3.8+**
- **Ollama**: Must be installed and running locally.
- **Microphone & Speakers**
- **OS**: Windows (optimized), Mac/Linux (supported core logic).

---

## ⚙️ Installation

1. **📥 Clone or Download** this repository.

2. **📦 Install Dependencies**  
   run the following command in your terminal:
   ```bash
   pip install -r requirements.txt
   ```
   > *Note: You may need system-level dependencies for PyAudio (e.g., `PortAudio` on Linux/Mac).*

3. **🦙 Setup Ollama**  
   - [Download Ollama](https://ollama.com)
   - Pull the model:
     ```bash
     ollama pull mistral:7b
     ```
   - Ensure the server is running (`ollama serve`).

---

## 🚀 Usage

1. **Start the Assistant**
   ```bash
   python main.py
   ```

2. **Interact**
   - **Wait** for: *"System initialized. Say 'zoro' to activate."*
   - **Say "Zoro"** to wake it up.
   - **Speak Commands**:
     - *"What time is it?"*
     - *"Open C:/Users/Downloads"*
     - *"Create a file called note.txt with content Hello World"*
     - *"Who is the president of France?"*
   - **End Session**: Say *"Finish"* to stop listening, or *"Exit"* to close the app.

---

## ❓ Troubleshooting

- **🎤 Microphone Issues**: Check your OS default input device.
- **🔴 Ollama Error**: Ensure Ollama is running in the background.
- **🤷 "Zoro" not detected**: Try speaking clearly and check background noise levels.
