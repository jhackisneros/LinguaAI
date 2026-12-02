import json
from ai.offline import evaluate_text

text = """
Yesterday I go to school with my friends.
After school, we played football in the park.
I like spending time with my friends because
we always have fun together.
On weekends, we sometimes visit the city center
and eat at our favorite restaurant.
Next summer, I would like to travel to London
and practice my English.
"""

print("Analizando texto con LinguaAI...")
print()

result = evaluate_text(text)

print(json.dumps(
    result,
    indent=4,
    ensure_ascii=False
))
