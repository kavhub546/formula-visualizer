from pydantic import BaseModel
from typing import List


class Relationship(BaseModel):
    source: str
    target: str
    relation: str


class LearningStep(BaseModel):
    step: int
    concept: str
    description: str


class StoryScene(BaseModel):
    scene: int
    title: str
    narration: str
    visual: str


class FormulaKnowledge(BaseModel):

    formula_name: str

    formula: str

    domain: str

    explanation: str

    variables: List[str]

    concepts: List[str]

    relationships: List[Relationship]

    learning_path: List[LearningStep]

    storyboard: List[StoryScene]

    real_world_example: str