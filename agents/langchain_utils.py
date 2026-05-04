import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables once when the helper is imported.
load_dotenv()

OPENROUTER_API_BASE = "https://openrouter.ai/api/v1"
OPENROUTER_MODEL = "openrouter/free"


def get_openrouter_chat_model(temperature: float = 0.0) -> ChatOpenAI:
    """Return a LangChain ChatOpenAI client configured for OpenRouter."""
    return ChatOpenAI(
        model_name=OPENROUTER_MODEL,
        temperature=temperature,
        openai_api_base=OPENROUTER_API_BASE,
        openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    )


def build_chat_messages(system_prompt: str, user_prompt: str):
    """Create LangChain chat messages from a system and user prompt."""
    return [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt),
    ]


def run_chat(llm: ChatOpenAI, system_prompt: str, user_prompt: str) -> str:
    """Run a chat prompt through a LangChain ChatOpenAI instance and return text."""
    messages = build_chat_messages(system_prompt, user_prompt)
    response_message = llm.invoke(messages)
    return response_message.content
