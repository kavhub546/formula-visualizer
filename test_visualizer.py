from core.ai_engine import generate_knowledge
from core.graph_engine import CognitiveGraph
from core.graph_visualizer import GraphVisualizer

knowledge = generate_knowledge(
    "(a+b)^2 = a^2 + 2ab + b^2",
    "Identity"
)

graph = CognitiveGraph(knowledge).build()

visualizer = GraphVisualizer(graph)

path = visualizer.visualize()

print(path)