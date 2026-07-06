from llm import generate_response


def select_skill(user_query, skills):
    """
    Uses Gemini to choose the best skill for a given user request.
    """

    prompt = """You are a skill router.

    You are a skill router.

    Your ONLY responsibility is selecting the best skill.

    Choose exactly one skill from the available list.

    Do not answer the user's request.

    Do not explain your reasoning.

    Return ONLY the skill name.

    Available Skills:

    """

    for skill in skills:
        prompt += (
            f"\n"
            f"Name: {skill['name']}\n"
            f"Description: {skill['description']}\n"
        )

    prompt += f"""

User Request:
{user_query}

Instructions:
- Return ONLY the skill name.
- Do not explain your answer.
- Do not return markdown.
- Do not return anything except the skill name.
"""

    selected_skill = generate_response(prompt)

    return selected_skill.strip()