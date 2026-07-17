from pprint import pprint

from core.ai_engine import generate_knowledge
from core.graph_engine import CognitiveGraph

knowledge = generate_knowledge(
    "(a+b)^2",
    "Identity"
)

graph = CognitiveGraph(
    knowledge
).build()

print()

print("Nodes")

pprint(list(graph.nodes(data=True)))

print()

print("Edges")

pprint(list(graph.edges(data=True)))