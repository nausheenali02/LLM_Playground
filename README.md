# LLM Playground – Interactive AI Assistant

## Overview

LLM Playground is an interactive AI application built using Python, Streamlit, and Google's Gemini API. It allows users to experiment with prompts, customize AI behaviour, compare responses, and generate structured JSON outputs.

## Features

- **Single Prompt Generation:** Generate AI responses from user prompts.
- **Prompt Comparison:** Compare responses from two different prompts side by side.
- **Custom System Instructions:** Control the behaviour and response style of the AI assistant.
- **Temperature Control:** Adjust response creativity and randomness.
- **Maximum Output Tokens:** Configure the maximum response length.
- **JSON Response Mode:** Generate structured JSON outputs.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Interactive frontend |
| Google Gemini API | AI response generation |
| Google GenAI SDK | Gemini API integration |
| python-dotenv | Environment variable management |

## Project Structure

```text
LLM_Playground/
│
├── llm/
│   ├── __init__.py
│   └── model.py
│
├── utils/
│   ├── __init__.py
│   └── prompt_utils.py
│
├── app.py
├── test_model.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nausheenali02/LLM_Playground
cd LLM_Playground
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_actual_api_key
```

Get your API key from Google AI Studio.

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the application at:

`http://localhost:8501`

## Testing

To test the Gemini API connection independently:

```bash
python test_model.py
```

## Application Screenshots

Screenshots demonstrating the application:

- Single Prompt Generation
- Prompt Comparison
- JSON Response Mode

## Learning Outcomes

Through this project, I explored:

- Integration of Large Language Models using an API.
- Prompt engineering and system instructions.
- Model parameter configuration.
- Comparing AI-generated responses.
- Generating structured JSON outputs.
- Building interactive AI applications using Streamlit.

## Author

**Nausheen Ali**

GitHub: https://github.com/nausheenali02

Project: LLM Playground – Interactive AI Assistant
