import os
from openai import OpenAI

def generate_wellness_plan(health_data: str) -> str:
    """Generate a wellness plan using OpenAI. Returns markdown text or an error string."""
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        return "⚠️ **Error:** The OPENAI_API_KEY environment variable is not set. Please add it in the Space's secrets to enable inference."

    try:
        from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
        client = OpenAI(api_key=openai_api_key)
        user_message = USER_PROMPT_TEMPLATE.format(health_data=health_data)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"⚠️ **Error during generation:** {str(e)}"
