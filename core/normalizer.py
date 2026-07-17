from copy import deepcopy
from rapidfuzz import process, fuzz


def find_best_concept(name: str, concepts: list) -> str:
    """
    Finds the closest matching concept already present.
    Prevents duplicate nodes like:
    Variables
    Introduction to Variables
    """

    if not concepts:
        return name

    match = process.extractOne(
        name,
        concepts,
        scorer=fuzz.token_sort_ratio
    )

    if match and match[1] >= 75:
        return match[0]

    return name


def normalize_knowledge(data: dict) -> dict:
    """
    Cleans Gemini output so every downstream module receives
    a consistent knowledge representation.
    """

    data = deepcopy(data)

    # ----------------------------------------------------
    # Default structure
    # ----------------------------------------------------

    defaults = {
        "formula_name": "",
        "formula": "",
        "domain": "",
        "explanation": "",
        "variables": [],
        "concepts": [],
        "relationships": [],
        "learning_path": [],
        "storyboard": [],
        "real_world_example": ""
    }

    for key, value in defaults.items():
        data.setdefault(key, value)

    # ----------------------------------------------------
    # Variables
    # ----------------------------------------------------

    cleaned_variables = []

    for var in data["variables"]:

        if isinstance(var, dict):
            cleaned_variables.append(var.get("name", "").strip())

        elif isinstance(var, str):
            cleaned_variables.append(var.strip())

    data["variables"] = sorted(
        list(set(filter(None, cleaned_variables)))
    )

    # ----------------------------------------------------
    # Initial Concept Set
    # ----------------------------------------------------

    concepts = set()

    for c in data["concepts"]:
        concepts.add(c.strip())

    # Variables become concepts

    for v in data["variables"]:
        concepts.add(v)

    # Relationship nodes

    for rel in data["relationships"]:

        if rel.get("source"):
            concepts.add(rel["source"].strip())

        if rel.get("target"):
            concepts.add(rel["target"].strip())

    concept_list = sorted(list(concepts))

    # ----------------------------------------------------
    # Normalize Learning Path
    # ----------------------------------------------------

    normalized_learning = []

    for step in data["learning_path"]:

        concept = step.get("concept", "").strip()

        node = find_best_concept(
            concept,
            concept_list
        )

        step["node"] = node

        concepts.add(node)

        normalized_learning.append(step)

    data["learning_path"] = sorted(
        normalized_learning,
        key=lambda x: x.get("step", 999)
    )

    concept_list = sorted(list(concepts))

    # ----------------------------------------------------
    # Normalize Relationships
    # ----------------------------------------------------

    normalized_relationships = []

    seen = set()

    for rel in data["relationships"]:

        source = find_best_concept(
            rel.get("source", ""),
            concept_list
        )

        target = find_best_concept(
            rel.get("target", ""),
            concept_list
        )

        relation = rel.get("relation", "related_to")

        key = (source, target, relation)

        if key in seen:
            continue

        seen.add(key)

        normalized_relationships.append({
            "source": source,
            "target": target,
            "relation": relation
        })

    data["relationships"] = normalized_relationships

    # ----------------------------------------------------
    # Final Concepts
    # ----------------------------------------------------

    for step in data["learning_path"]:
        concepts.add(step["node"])

    data["concepts"] = sorted(list(concepts))

    return data