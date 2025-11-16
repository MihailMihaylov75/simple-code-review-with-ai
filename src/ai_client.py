import os
from functools import lru_cache

from openai import OpenAI

DEFAULT_MODEL = "gpt-5-mini"


@lru_cache(maxsize=1)
def get_client() -> OpenAI:
    """
    Returns a singleton OpenAI client instance.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY environment variable is not set.")
    return OpenAI(api_key=api_key)


def review_code_string(code: str, language: str = "python") -> str:
    """
    Sends the given code snippet to the LLM and returns a code review.

    :param code: Source code to be reviewed.
    :param language: Programming language of the source code.
    :return: Review text produced by the model.
    """
    client = get_client()

    system_message = (
        "You are a strict senior software engineer performing a code review. "
        "You review code for correctness, readability, maintainability and adherence to best practices. "
        "Focus on concrete, actionable suggestions. "
        "Assume the author is a junior developer."
    )

    user_message = (
        f"Language: {language}\n\n"
        f"Please review the following code and provide:\n"
        f"- A short overall summary\n"
        f"- A list of concrete issues (if any)\n"
        f"- Suggested refactorings or improvements\n\n"
        f"Code:\n```{language}\n{code}\n```"
    )

    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message},
        ],
    )

    return response.choices[0].message.content
