from core.ai_engine import generate_knowledge
from core.graph_engine import CognitiveGraph
from core.video_script import generate_video_script


class KnowledgeEngine:

    def __init__(self, formula, formula_type):

        self.knowledge = generate_knowledge(
            formula,
            formula_type
        )

        self.graph = CognitiveGraph(
            self.knowledge
        ).build()

        self.video_script = generate_video_script(
            self.knowledge
        )

    def get_knowledge(self):
        return self.knowledge

    def get_graph(self):
        return self.graph

    def get_video_script(self):
        return self.video_script