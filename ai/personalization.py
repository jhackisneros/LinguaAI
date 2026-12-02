from database.profile import get_profile


def personalize_prompt(prompt):

    profile = get_profile()

    instructions = f"""
STUDENT LEARNING PROFILE

Native language: {profile["native_language"]}
Target language: {profile["target_language"]}
Preferred English variety: {profile["accent"]}
Target CEFR level: {profile["target_level"]}
Learning goal: {profile["goal"]}

PERSONALIZATION RULES

- Adapt teaching explanations to the native language.
- Keep English examples in English.
- Adapt exercises to the learning goal.
- Respect valid British and American English variants.
- Never assume errors based on nationality.
- Never invent pronunciation errors from written text.
- The target level must not influence the assessed level.
- Evaluate the student's actual demonstrated ability.
- Preserve the requested response format.
- Do not invent grammatical errors.
- Accept correct expressions such as "go to school".

"""

    return instructions + "\n" + prompt
