"""Invents a brand-new, original dancing animal character each day."""

import json
import os
import random
import re
from datetime import date
from difflib import SequenceMatcher

from pydantic import BaseModel, Field

import config


class Character(BaseModel):
    name: str = Field(description="A short, fun, original first name, never a famous character's name")
    species: str = Field(description="The animal, e.g. 'red panda' or 'axolotl'")
    look: str = Field(description="Body colors, size, fur/feathers/scales and face details, 1-2 sentences")
    outfit: str = Field(description="What the character wears, 1 sentence")
    personality: str = Field(description="3-5 words, e.g. 'shy at first, then wild'")
    dance_style: str = Field(description="The kind of dance, e.g. 'robot popping' or 'bhangra'")
    signature_move: str = Field(description="One special move viewers will remember")
    mini_story: str = Field(description="A tiny 3-beat story for the video: start, twist, ending")


# ---------- memory (so characters never repeat) ----------

def _memory_file(mock=False):
    # Test runs use a separate file so they never fill your real character list.
    return config.CHARACTERS_FILE.replace(".json", "_test.json") if mock else config.CHARACTERS_FILE


def load_characters(mock=False):
    path = _memory_file(mock)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_character(character: Character, mock=False):
    all_chars = load_characters(mock)
    entry = character.model_dump()
    entry["date"] = date.today().isoformat()
    all_chars.append(entry)
    path = _memory_file(mock)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(all_chars, f, indent=2, ensure_ascii=False)


# ---------- safety and duplicate checks ----------

def _words(text):
    return re.sub(r"[^a-z ]", " ", text.lower())


def find_problem(character: Character, old_characters):
    """Returns a reason string if the character is not allowed, otherwise None."""
    name_text = f" {_words(character.name)} "
    all_text = f" {_words(' '.join(character.model_dump().values()))} "

    for banned in config.BANNED_NAMES:
        if f" {banned} " in name_text:
            return f"name looks like the famous character '{banned}'"
        if len(banned.split()) > 1 and f" {banned} " in all_text:
            return f"description mentions the famous character '{banned}'"

    new_look = f"{character.look} {character.outfit}".lower()
    for old in old_characters:
        if old["name"].strip().lower() == character.name.strip().lower():
            return f"the name '{character.name}' was already used on {old.get('date')}"
        # Only compare looks when it's the same animal.
        if old["species"].strip().lower() != character.species.strip().lower():
            continue
        old_look = f"{old['look']} {old['outfit']}".lower()
        if SequenceMatcher(None, new_look, old_look).ratio() > config.SIMILARITY_LIMIT:
            return f"looks too similar to '{old['name']}' from {old.get('date')}"
    return None


# ---------- the AI part ----------

def _build_request(song, bpm, old_characters, rejected_reason):
    recent = old_characters[-60:]
    used_names = ", ".join(c["name"] for c in recent) or "none yet"
    used_species = ", ".join(sorted({c["species"] for c in recent[-15:]})) or "none yet"

    text = f"""Invent ONE brand-new, completely original cartoon animal character for a
short dance video on a family-friendly YouTube/Instagram channel.

Today's song: "{song}" at {bpm} BPM. Match the dance style to that energy.
Channel visual style: {config.CHANNEL_STYLE}

Rules:
- 100% original. Do NOT copy or resemble any character from films, TV, games,
  mascots or brands (no Disney, Pixar, DreamWorks, Pokemon, Sanrio, etc.).
- Names already used (never reuse): {used_names}
- Species used recently (pick something different): {used_species}
- Surprise people: unusual animals, unexpected outfit and dance combos are great.
- Keep it wholesome and suitable for all ages."""
    if rejected_reason:
        text += f"\n\nYour last idea was rejected because: {rejected_reason}. Try something very different."
    return text


def generate_character(song, bpm, mock=False, max_tries=4):
    old_characters = load_characters(mock)
    reason = None

    for attempt in range(1, max_tries + 1):
        if mock:
            character = _mock_character()
        else:
            from google import genai  # imported here so --mock works without it

            client = genai.Client()  # reads GEMINI_API_KEY from your environment
            response = client.models.generate_content(
                model=config.TEXT_MODEL,
                contents=_build_request(song, bpm, old_characters, reason),
                config={
                    "response_mime_type": "application/json",
                    "response_schema": Character,
                    "temperature": 1.2,
                },
            )
            character = Character.model_validate_json(response.text)

        reason = find_problem(character, old_characters)
        if reason is None:
            save_character(character, mock)
            return character
        print(f"  Attempt {attempt}: rejected ({reason}), trying again...")

    raise RuntimeError("Could not create a new original character. Run again.")


# ---------- fake character for testing without an API key ----------

def _mock_character():
    animals = ["axolotl", "pangolin", "snow leopard", "flamingo", "capybara",
               "chameleon", "hedgehog", "toucan", "red panda", "octopus"]
    names = ["Zuzu", "Brimble", "Kito", "Marigold", "Pip", "Tavi", "Oolo",
             "Fenna", "Jabari", "Lumo", "Ressa", "Wobbe"]
    colors = ["mint green", "sunset orange", "lavender", "golden", "teal", "rosy pink"]
    species = random.choice(animals)
    color = random.choice(colors)
    return Character(
        name=random.choice(names),
        species=species,
        look=f"A small round {color} {species} with big sparkly eyes and a tiny smile.",
        outfit=f"A {random.choice(colors)} sequin jacket and oversized sneakers.",
        personality="shy at first, then wild",
        dance_style=random.choice(["robot popping", "bhangra", "disco", "hip-hop", "salsa"]),
        signature_move="a spinning tail-whip that ends in a freeze pose",
        mini_story="Peeks nervously at the dance floor; trips on the first beat; "
                   "then nails the signature move and the crowd lights cheer.",
    )
