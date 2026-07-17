def generate_video_script(knowledge):
    """
    Use the AI-generated storyboard directly.
    """

    if "storyboard" in knowledge and knowledge["storyboard"]:
        return knowledge["storyboard"]

    return []