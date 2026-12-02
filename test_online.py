from ai.online import generate_response

print("Conectando con LinguaAI Online...")
print()

prompt = """
Actua como profesor de ingles.

Corrige la siguiente frase:
Yesterday I go to school with my friends.

Identifica solamente los errores reales.
Explica la correccion en espanol.
No inventes errores adicionales.
"""

result = generate_response(prompt)

print(result)
