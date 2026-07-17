from pprint import pprint

from core.ai_engine import generate_knowledge
from core.video_script import generate_video_script

knowledge = generate_knowledge(
    "(a+b)^2 = a^2+2ab+b^2",
    "Identity"
)

script = generate_video_script(
    knowledge
)

pprint(script)