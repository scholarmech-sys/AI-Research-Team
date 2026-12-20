
from crewai import LLM


def get_groq_llm(api_key):

    llm = LLM(
        model="openai/openai/gpt-oss-120b",

        custom_openai=True,

        base_url="https://api.groq.com/openai/v1",

        api_key=api_key,

        temperature=0.2,

        context_window_size=131072
    )

    return llm
