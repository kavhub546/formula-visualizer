from pyvis.network import Network
import os


class GraphVisualizer:

    def __init__(self, graph):

        self.graph = graph

    def visualize(self, output_path="generated/graph.html"):

        net = Network(
            height="800px",
            width="100%",
            directed=True,
            bgcolor="#FAFAFA",
            font_color="black"
        )

        # --------------------------------------------------
        # Node Colors
        # --------------------------------------------------

        colors = {

            "domain": "#546E7A",

            "formula": "#8E24AA",

            "learning": "#FB8C00",

            "concept": "#1E88E5",

            "application": "#43A047"

        }

        # --------------------------------------------------
        # Node Sizes
        # --------------------------------------------------

        sizes = {

            "domain": 36,

            "formula": 46,

            "learning": 30,

            "concept": 24,

            "application": 26

        }

        # --------------------------------------------------
        # Nodes
        # --------------------------------------------------

        for node, attrs in self.graph.nodes(data=True):

            node_type = attrs.get(
                "node_type",
                "concept"
            )

            net.add_node(

                node,

                label=attrs.get(
                    "label",
                    node
                ),

                color=colors.get(
                    node_type,
                    "#90A4AE"
                ),

                size=sizes.get(
                    node_type,
                    24
                ),

                title=node_type,

                borderWidth=2

            )

        # --------------------------------------------------
        # Edges
        # --------------------------------------------------

        for source, target, attrs in self.graph.edges(data=True):

            net.add_edge(

                source,

                target,

                title=attrs.get(
                    "relation",
                    ""
                ),

                arrows="to",

                smooth=True

            )

        # --------------------------------------------------
        # Layout Options
        # --------------------------------------------------

        net.set_options("""

        var options = {

          "layout": {

            "improvedLayout": true

          },

          "physics": {

            "enabled": true,

            "barnesHut": {

              "gravitationalConstant": -5000,

              "centralGravity": 0.15,

              "springLength": 220,

              "springConstant": 0.04,

              "damping": 0.12

            },

            "minVelocity": 0.75

          },

          "interaction": {

            "hover": true,

            "navigationButtons": true,

            "keyboard": true

          },

          "edges": {

            "smooth": {

              "type": "dynamic"

            },

            "color": {

              "inherit": false,

              "color": "#666666"

            },

            "width": 2

          },

          "nodes": {

            "shape": "dot",

            "font": {

              "size": 18,

              "face": "Arial"

            }

          }

        }

        """)

        os.makedirs(
            "generated",
            exist_ok=True
        )

        net.save_graph(
            output_path
        )

        return output_path