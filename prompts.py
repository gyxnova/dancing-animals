"""Turns a character into ready-to-use prompts for an AI video model."""

import config


def beat_hint(bpm: int) -> str:
    """Describes the tempo in words video models understand."""
    beats_per_clip = round(bpm / 60 * config.SECONDS_PER_CLIP)
    if bpm < 90:
        speed = "slow, smooth, groovy"
    elif bpm < 120:
        speed = "medium-tempo, bouncy"
    elif bpm < 140:
        speed = "upbeat, energetic"
    else:
        speed = "very fast, high-energy"
    return (f"{speed} dancing in a steady rhythm of {bpm} beats per minute "
            f"(about {beats_per_clip} beats in {config.SECONDS_PER_CLIP} seconds, every move landing on a beat)")


def _clean(text: str) -> str:
    text = text.strip().rstrip(".")
    if len(text) > 1 and text[1].isupper():  # keep acronyms like "DJ" as they are
        return text
    return text[:1].lower() + text[1:]


def build_video_prompts(character, bpm: int):
    c = character
    # The same description goes into every clip so the character looks identical.
    who = f"{c.name}, an original cartoon {c.species}. {c.look.strip()} Wearing {_clean(c.outfit)}"
    rhythm = beat_hint(bpm)
    story = [s.strip() for s in c.mini_story.replace(";", ".").split(".") if s.strip()]
    while len(story) < config.CLIPS_PER_VIDEO:
        story.append("Keeps dancing with growing confidence")

    clip_actions = [
        f"Opening: {story[0]}. Then starts {c.dance_style} moves, {rhythm}.",
        f"Middle: {story[1]}. Dancing {c.dance_style} with the personality '{c.personality}', {rhythm}.",
        f"Finale: {story[2]}. Performs the signature move: {c.signature_move}. "
        f"Ends in a big confident pose, {rhythm}.",
    ][: config.CLIPS_PER_VIDEO]

    prompts = []
    for i, action in enumerate(clip_actions, 1):
        prompts.append(
            f"Clip {i} of {config.CLIPS_PER_VIDEO}, {config.SECONDS_PER_CLIP} seconds. "
            f"Character: {who}. "
            f"Action: {action} "
            f"Style: {config.CHANNEL_STYLE}. "
            f"Camera: steady, gentle movement, character centered. "
            f"No text, no music, no copyrighted characters or logos."
        )
    return prompts
