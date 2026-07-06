from pathlib import Path
import frontmatter


SKILLS_DIR = Path("skills")


def load_skills():
    """
    Discover all available skills and return their metadata.
    """

    skills = []

    for skill_folder in SKILLS_DIR.iterdir():

        if not skill_folder.is_dir():
            continue

        skill_file = skill_folder / "SKILL.md"

        if not skill_file.exists():
            continue

        post = frontmatter.load(skill_file)

        skills.append({
            "name": post.metadata.get("name"),
            "description": post.metadata.get("description"),
            "path": skill_folder
        })

    return skills

def get_skill_by_name(skills, name):
    """
    Returns the skill dictionary matching the given skill name.
    """

    for skill in skills:
        if skill["name"].strip().lower() == name.strip().lower():
            return skill

    return None


# if __name__ == "__main__":

#     skills = load_skills()

#     for skill in skills:
#         print(skill)
