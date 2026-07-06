from skill_loader import load_skills, get_skill_by_name
from skill_router import select_skill
from prompt_builder import build_prompt
from llm import generate_response


def main():

    skills = load_skills()

    for skill in skills:
        print(f"{skill['name']}")

    print("\n")

    while True:

        user_query = input("\nEnter your request (or type 'exit'): ")

        if user_query.lower() == "exit":
            print("\n")
            break

        print("\nRouting request...")

        selected_skill_name = select_skill(user_query, skills)

        print(f"Selected Skill: {selected_skill_name}")

        selected_skill = get_skill_by_name(skills, selected_skill_name)

        if selected_skill is None:
            print("Could not find the selected skill.")
            continue

        print("Loading skill resources...")

        final_prompt = build_prompt(selected_skill, user_query)

        print("Generating response...\n")

        response = generate_response(final_prompt)
        
        print("Response")
        print("=" * 60)
        print(response)


if __name__ == "__main__":
    main()