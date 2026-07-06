from pathlib import Path
import frontmatter


def build_prompt(skill, user_query):

    skill_path = skill["path"]

    prompt = """You are an AI assistant using a specialized Skill.

            Always follow the loaded skill instructions.

            Do not ask follow-up questions unless absolutely necessary.

            If information is missing, make reasonable assumptions and continue.

            Generate the final answer directly."""

    skill_file = skill_path / "SKILL.md"

    post = frontmatter.load(skill_file)

    prompt += "# SKILL\n\n"
    prompt += post.content

    markdown_files = sorted(skill_path.rglob("*.md"))

    for file in markdown_files:

        if file.name == "SKILL.md":
            continue

        with open(file, "r", encoding="utf-8") as f:

            prompt += f"\n\n===== {file.relative_to(skill_path)} =====\n"
            prompt += f.read()

    prompt += f"""

========================
USER REQUEST
========================

{user_query}
"""

    return prompt