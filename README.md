# LLM Conversation Manager

An interactive, command-line chat application built using **LangChain** that manages conversation history dynamically and interfaces with multiple Large Language Models (LLMs). The project demonstrates how to initialize, maintain chat state (history), and switch between **Google Gemini** (`gemini-3.5-flash`) and **Mistral AI** (`mistral-small-latest`) models.

---

## 📊 Program Flow & I/O Block Diagram

The diagram below illustrates the detailed execution sequence, input/output boundaries, and memory state flow of the application.

```mermaid
graph TD
    %% Styling Definitions
    classDef io fill:#f7768e,stroke:#333,stroke-width:2px,color:#fff;
    classDef process fill:#7aa2f7,stroke:#333,stroke-width:1px,color:#fff;
    classDef storage fill:#ff9e64,stroke:#333,stroke-width:2px,color:#000;
    classDef api fill:#9ece6a,stroke:#333,stroke-width:1px,color:#000;

    %% Workflow Nodes
    Start([Start Application]) --> LoadEnv[Load environment variables via python-dotenv]
    LoadEnv --> InitModels[Initialize LLM Models:<br/>1. ChatGoogleGenerativeAI<br/>2. ChatMistralAI]
    InitModels --> InitState[Initialize Conversation History list: messages = []]
    
    InitState --> LoopStart{CLI Loop Active}
    
    %% Input / Output
    LoopStart --> |Get Prompt| GetInput[/Input: User prompt text/]:::io
    GetInput --> CreateHumanMsg[Convert to HumanMessage]:::process
    
    %% State modification
    CreateHumanMsg --> AppendHuman[Append HumanMessage to messages list]:::process
    AppendHuman --> ReadHistory[(Conversation History State)]:::storage
    
    %% LLM Invocation
    ReadHistory --> InvokeLLM[Invoke LLM with current messages list history]:::process
    InvokeLLM -.-> |Send Prompt & History| RemoteAPI{{LLM API Call: Mistral / Gemini}}:::api
    RemoteAPI -.-> |Return Completion| InvokeLLM
    
    %% Parse and Store Response
    InvokeLLM --> CreateAIMsg[Extract AIMessage content]:::process
    CreateAIMsg --> AppendAI[Append AIMessage to messages list]:::process
    AppendAI --> WriteHistory[(Conversation History State)]:::storage
    
    %% Output
    WriteHistory --> PrintOutput[\Output: Print Response to Terminal/]:::io
    PrintOutput --> LoopStart
    
    %% Node Class Assignments
    class GetInput,PrintOutput io;
    class LoadEnv,InitModels,InitState,CreateHumanMsg,AppendHuman,InvokeLLM,CreateAIMsg,AppendAI process;
    class ReadHistory,WriteHistory storage;
    class RemoteAPI api;
```

---

## 🛠️ Features

* **Context Retention:** Conversation history is maintained using LangChain's structural message representations (`HumanMessage`, `AIMessage`).
* **Multi-Model Support:** Configured for both Google Gemini (`gemini-3.5-flash`) and Mistral (`mistral-small-latest`).
* **Interactive CLI:** Loop-based prompt handler for uninterrupted chat sessions.

---

## ⚙️ Prerequisites & Setup

### 1. Clone or Move files into Directory
Ensure the directory structure matches the repository layout:
```text
llm-conversation-manager/
├── .gitignore
├── .env                  # To be created by user
├── main.py               # Application entrypoint
└── README.md             # Project documentation
```

### 2. Configure Environment Variables
Create a file named `.env` in the root directory and specify your API credentials:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
MISTRAL_API_KEY=your_mistral_api_key_here
```

### 3. Create and Activate Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows (cmd/Powershell)
.\venv\Scripts\activate
```

### 4. Install Dependencies
Install the required packages using pip:
```bash
pip install python-dotenv langchain-google-genai langchain-mistralai langchain
```

---

## 🚀 How to Run

Execute the main Python script:
```bash
python main.py
```

### Prompt Interaction Example:
```text
Enter Prompt: Hello, who are you?
I am a language model trained by Mistral AI...
Enter Prompt: What did I just ask you?
You asked me who I am.
```
