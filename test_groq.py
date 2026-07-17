from core.groq_client import generate

response = generate("""
Return ONLY this JSON:

{
    "name":"Groq Working"
}
""")

print(response)