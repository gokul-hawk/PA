# 📘 Zoro Voice Assistant Documentation

This document provides a technical overview of the **Zoro Voice Assistant**, including its architecture, code structure, and guides for extending functionality.

## 📑 Table of Contents
- [Architecture Overview](#-architecture-overview)
- [Codebase Structure](#-codebase-structure)
- [Tool Reference](#-tool-reference)
- [Extending the Project](#-extending-the-project)
- [Troubleshooting](#-troubleshooting)

---

## 🏗️ Architecture Overview

1. **🎙️ Voice Input (Speech-to-Text)**  
   The system listens for a specific "wake word" (**"zoro"**). Once detected, it switches to a continuous listening mode to capture the user's full command.

2. **📝 Text Processing**  
   The captured audio is converted to text.

3. **🤖 Agent & Tools (LangChain)**  
   The text is sent to a LangChain agent powered by the `mistral:7b` model via Ollama.
   - The agent decides if it needs to use a specific **Tool** (e.g., check time, create file) or just answer using its internal knowledge.

4. **⚡ Action/Response**  
   - If a **Tool** is called, the corresponding Python function executes. The result is fed back to the LLM to generate a natural language response.
   - If **No Tool** is needed, the LLM generates the answer directly.

5. **🗣️ Voice Output (Text-to-Speech)**  
   The final text response is converted back to speech and played to the user.

---

## 📂 Codebase Structure

### `main.py`
**The Entry Point**
- **`main()`**: The core loop.
  - 👂 Listens for the wake word using `listen_for_wake_word`.
  - 🔄 Once woken, enters a sub-loop `listen_continuous` to capture commands.
  - 🧠 Passes the command to `agent.run_agent`.
  - 🗣️ Speaks the response.
  - 🚪 Handles exit commands ("exit", "bye").

### `agent.py`
**The Brain**
- **`run_agent(user_input)`**: Main function called by `main.py`. Manages chat history and invokes the LLM.
- **LLM Setup**: Initializes `ChatOllama` with `mistral:7b`.
- **Tool Binding**: Defines tools (`time_tool`, `open_path_tool`, etc.) and binds them to the LLM so it knows when to call them.
- **Tool Execution Logic**: Parses the LLM's response to check if it wants to call a tool, executes the corresponding function in `tools.py`, and returns the result.

### `tools.py`
**The Capabilities**
- 🕒 **`get_current_time()`**: Returns formatted system time.
- 📂 **`open_path(path)`**: Uses `os.startfile` (Windows) to open a file or directory.
- 📄 **`create_file(filename, content)`**: Writes text content to a new file.
- 🖥️ **`get_system_info()`**: Uses `psutil` and `platform` to return RAM, CPU, and OS details.
- 🧠 **`answer_general_question(question)`**: A marker tool to signal that the user's request is general knowledge.

### `voice_interface.py`
**The Ears & Mouth**
- **`speak(text)`**: Uses `pyttsx3` to convert text to audible speech.
- **`listen_for_wake_word(wake_word)`**: Listens indefinitely until the specific wake word is detected.
- **`listen_continuous(stop_word)`**: Listens and returns text until silence or a stop word is detected.

---

## 🛠️ Tool Reference

| Tool Name | Python Function | Description | Arguments |
|-----------|----------------|-------------|-----------|
| **time_tool** | `get_current_time` | Returns current system time. | None |
| **open_path_tool** | `open_path` | Opens a file or folder. | `path` (str) |
| **create_file_tool** | `create_file` | Creates a text file. | `filename` (str), `content` (str) |
| **system_info_tool** | `get_system_info` | Returns RAM/CPU/OS info. | None |
| **answer_general_question_tool** | `answer_general_question` | Handles general Q&A. | `question` (str) |

---

## 🚀 Extending the Project

### Adding a New Tool

1. **Define the Function in `tools.py`**  
   Write a Python function that performs the desired action.
   ```python
   def my_new_feature(arg1):
       # logic here
       return "Done!"
   ```

2. **Create the Tool Wrapper in `agent.py`**  
   Import your function and wrap it with the `@tool` decorator.
   ```python
   from tools import my_new_feature

   @tool
   def my_new_tool(arg1: str):
       """Description of what this tool does."""
       return my_new_feature(arg1)
   ```

3. **Register the Tool**  
   Add `my_new_tool` to the `tools` list in `agent.py`:
   ```python
   tools = [time_tool, ..., my_new_tool]
   ```
   Update the `selected_tool` dictionary in `run_agent`:
   ```python
   selected_tool = {..., "my_new_tool": my_new_tool}[tool_call["name"].lower()]
   ```

4. **Restart**  
   Relaunch `main.py` to use the new capability.

---

## ❓ Troubleshooting

- **"Path not found"**: Ensure you are using absolute paths or the correct relative path from where `main.py` is running.
- **Stuck Listening**: The sensitivity might be too low or background noise too high. Adjust `speech_recognition` settings in `voice_interface.py` if needed.
