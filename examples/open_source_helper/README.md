## OpenSourceHelper  
### Your AI GitHub Mentor 
**Built with Orchestral AI + Ollama**

OpenSourceHelper is a **local AI agent** that helps developers:

- Understand open-source repositories  
- Explain code in simple language  
- Find beginner-friendly issues  
- Generate professional PR descriptions  
- Learn how to contribute to open source  

Runs **100% locally** using Ollama – **no API cost, full privacy**.

---

## Features

- Read project files  
- Explain code line-by-line  
- Find TODOs & improvement areas  
- Generate PR descriptions  
- Mentor beginners  
- Streaming responses  
- Fully offline  
- Safe sandbox workspace  

---

## Tech Stack

- Python **3.13+**
- Orchestral AI
- Ollama (Local LLM)
- Tool-capable model (Mistral / Llama / Qwen)

---

## Model Compatibility

| Model | Tool Support | Status |
|--------|---------------|--------|
| gemma3:1b | ❌ No | Chat only |
| mistral:7b | ✅ Yes | Recommended |
| llama3.1:8b | ✅ Yes | Best |
| qwen2.5 | ✅ Yes | Works |

> Tool-based agents **require models that support function calling**  
> `gemma3:1b` will NOT work with tools.

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/orchestralAI/orchestral-ai.git
cd orchestral-ai
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install orchestral-ai
```

### 4. Install Ollama
```bash
curl -fsSL https://ollama.com/install.sh | sh
```
Verify:
```bash
ollama --version
```

### 5. Pull Model
```bash
ollama pull mistral:7b
```
---

## Setup Workspace
```bash
mkdir workspace
```

Add any repository:
```bash
git clone https://github.com/psf/requests workspace/requests
```
---

## Run Example
```bash
python examples/open_source_helper/open_source_helper.py
```

Open browser:
```bash
http://127.0.0.1:8000
```
---

## Example Prompts
```bash
Explain this repository
Summarize this project
Which file should I start with?
Find beginner issues
Search TODO comments
Explain this function
Write PR description for README fix
```
