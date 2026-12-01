# Learning LangChain with Python

I'm learning LangChain by trying things out in Python and keeping the examples here. Each script focuses on a small part of what I'm learning. This isn't a finished application; it's a place to practice and keep track of my progress.

If you're new to LangChain, you can follow the same order I did: start with a model call, then learn how prompts work, and finally connect steps into chains.

## What's in this repo?

- **`chat_models/`** — Calling a chat model, sending messages, and keeping a basic conversation history.
- **`prompt_templates/`** — Creating prompts from plain text and system/human messages.
- **`chains/`** — Connecting prompts and models, passing output between steps, and running work in parallel, conditionally.

## Suggested order

### 1. Chat models

Start with [1_chat_model_starter.py](chat_models/1_chat_model_starter.py). Then look at [2_chat_coversation.py](chat_models/2_chat_coversation.py) and [3_chat_model_history.py](chat_models/3_chat_model_history.py) to see how messages and conversation history are handled.

### 2. Prompt templates

Try [01_prompt_template.py](prompt_templates/01_prompt_template.py), then [02_prompt_message.py](prompt_templates/02_prompt_message.py). These show how to fill in prompt values and use different message roles.

### 3. Chains

The chain examples build on the earlier ideas:

- [01_chains_basic.py](chains/01_chains_basic.py) — a prompt, model, and output parser
- [02_chains_runnable.py](chains/02_chains_runnable.py) — composing runnable steps
- [03_chains_Sequential.py](chains/03_chains_Sequential.py) — using one step's output in the next
- [04_chains_parallel.py](chains/04_chains_parallel.py) — running two analysis steps on the same input

I find it helpful to run an example, change one input or prompt, and run it again to see what changes.

## Running the examples

The scripts use [Ollama](https://ollama.com/) to run models locally. Install Python and Ollama first, then download the models used in the scripts:

```powershell
ollama pull deepseek-r1:1.5b
ollama pull qwen3:1.7b
```

From the repository folder, set up Python and install the packages:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install langchain-core langchain-ollama python-dotenv
```

For example, run the first chat model script with:

```powershell
python .\chat_models\1_chat_model_starter.py
```

The examples are separate scripts and some ask for input in the terminal. Check the model name near the top of a script; Ollama needs to have that model downloaded before the script will run. The current examples use local models, so you don't need an API key to try them.
