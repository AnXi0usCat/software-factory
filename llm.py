import os

from openai import OpenAI


client = OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ.get("VLLM_API_KEY", "local"),
    timeout=180.0,
    max_retries=0,
)


def chat(
    system_prompt: str,
    user_prompt: str,
) -> str:

    response = client.chat.completions.create(
        model=os.environ["LLM_MODEL"],
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        temperature=0.1,
        max_tokens=8192,
    )

    choice = response.choices[0]

    if choice.finish_reason != "stop":
        raise RuntimeError(
            f"Incomplete response: {choice.finish_reason}"
        )

    content = choice.message.content

    if not content:
        raise RuntimeError("Model returned no content")

    return content
