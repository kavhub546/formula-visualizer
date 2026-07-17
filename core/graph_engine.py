import networkx as nx


class CognitiveGraph:

    def __init__(self, knowledge):

        self.knowledge = knowledge

        self.graph = nx.DiGraph()

    # -------------------------------------------------
    # Add Node
    # -------------------------------------------------

    def add_node(self, name, node_type):

        if not name:
            return

        if not self.graph.has_node(name):

            self.graph.add_node(
                name,
                label=name,
                node_type=node_type
            )

    # -------------------------------------------------
    # Build Graph
    # -------------------------------------------------

    def build(self):

        formula_name = self.knowledge.get(
            "formula_name",
            "Formula"
        )

        domain = self.knowledge.get(
            "domain",
            "Mathematics"
        )

        learning = self.knowledge.get(
            "learning_path",
            []
        )

        # -------------------------------------------------
        # Domain Node
        # -------------------------------------------------

        self.add_node(
            domain,
            "domain"
        )

        previous = domain

        # -------------------------------------------------
        # Learning Path
        # -------------------------------------------------

        learning_nodes = []

        for step in learning:

            concept = step.get(
                "concept",
                ""
            ).strip()

            if not concept:
                continue

            learning_nodes.append(concept)

            self.add_node(
                concept,
                "learning"
            )

            self.graph.add_edge(
                previous,
                concept,
                relation="prerequisite"
            )

            previous = concept

        # -------------------------------------------------
        # Formula Node
        # -------------------------------------------------

        self.add_node(
            formula_name,
            "formula"
        )

        self.graph.add_edge(
            previous,
            formula_name,
            relation="understand_formula"
        )

        # -------------------------------------------------
        # Variables (Only Used For Filtering)
        # -------------------------------------------------

        variables = set()

        for v in self.knowledge.get("variables", []):

            if isinstance(v, dict):

                variables.add(
                    v.get("name", "").strip()
                )

            else:

                variables.add(
                    str(v).strip()
                )

        # -------------------------------------------------
        # Related Concepts
        # -------------------------------------------------

        for concept in self.knowledge.get(
            "concepts",
            []
        ):

            concept = concept.strip()

            if not concept:
                continue

            if concept in variables:
                continue

            if concept in learning_nodes:
                continue

            if concept == formula_name:
                continue

            self.add_node(
                concept,
                "concept"
            )

            self.graph.add_edge(
                formula_name,
                concept,
                relation="related_to"
            )

        # -------------------------------------------------
        # Educational Relationships
        # -------------------------------------------------

        for rel in self.knowledge.get(
            "relationships",
            []
        ):

            source = rel.get(
                "source",
                ""
            ).strip()

            target = rel.get(
                "target",
                ""
            ).strip()

            if not source or not target:
                continue

            if source in variables or target in variables:
                continue

            self.add_node(
                source,
                "concept"
            )

            self.add_node(
                target,
                "concept"
            )

            self.graph.add_edge(
                source,
                target,
                relation=rel.get(
                    "relation",
                    "related_to"
                )
            )

        # -------------------------------------------------
        # Domain Specific Applications
        # -------------------------------------------------

        if domain.lower() == "physics":

            applications = [

                "Friction",

                "Projectile Motion",

                "Circular Motion",

                "Engineering",

                "Vehicle Dynamics"

            ]

        elif domain.lower() == "algebra":

            applications = [

                "Polynomial Expansion",

                "Quadratic Equations",

                "Factoring",

                "Coordinate Geometry",

                "Area Problems"

            ]

        elif domain.lower() == "geometry":

            applications = [

                "Coordinate Geometry",

                "Construction",

                "Architecture",

                "Engineering Design"

            ]

        elif domain.lower() == "calculus":

            applications = [

                "Optimization",

                "Curve Sketching",

                "Motion Analysis",

                "Differential Equations"

            ]

        else:

            applications = [

                "Advanced Topics",

                "Real World Applications"

            ]

        # -------------------------------------------------
        # Applications Chain
        # -------------------------------------------------

        previous = formula_name

        for app in applications:

            self.add_node(
                app,
                "application"
            )

            self.graph.add_edge(
                previous,
                app,
                relation="next_topic"
            )

            previous = app

        return self.graph

    # -------------------------------------------------
    # Statistics
    # -------------------------------------------------

    def info(self):

        return {

            "nodes": self.graph.number_of_nodes(),

            "edges": self.graph.number_of_edges()

        }