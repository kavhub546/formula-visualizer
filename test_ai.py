from pprint import pprint

from core.ai_engine import generate_knowledge

knowledge = generate_knowledge(
    "(a+b)^2",
    "Identity"
)

pprint(knowledge)