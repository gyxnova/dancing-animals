"""Run this every day.

    python main.py --song "Song Name" --bpm 120
    python main.py --song "Test" --bpm 120 --mock   (test without an API key)
"""

import argparse
import json
import os
from datetime import date

import config
from characters import generate_character
from prompts import build_video_prompts


def main():
    parser = argparse.ArgumentParser(description="Create today's dancing animal character.")
    parser.add_argument("--song", required=True, help="Trending song you will add later")
    parser.add_argument("--bpm", type=int, required=True, help="Song speed in beats per minute")
    parser.add_argument("--mock", action="store_true", help="Test with a fake character, no API needed")
    args = parser.parse_args()

    if not args.mock and not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY is not set. See README.md, or add --mock to test.")

    print(f"Creating today's dancer for '{args.song}' ({args.bpm} BPM)...")
    character = generate_character(args.song, args.bpm, mock=args.mock)
    prompts = build_video_prompts(character, args.bpm)

    folder = os.path.join(config.OUTPUT_FOLDER, date.today().isoformat())
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "character.json"), "w", encoding="utf-8") as f:
        json.dump({"song": args.song, "bpm": args.bpm, **character.model_dump()},
                  f, indent=2, ensure_ascii=False)
    with open(os.path.join(folder, "video_prompts.txt"), "w", encoding="utf-8") as f:
        f.write("\n\n".join(prompts))

    print(f"\n{config.INTRO_LINE} {character.name} the {character.species}!")
    print(f"  Look:   {character.look}")
    print(f"  Outfit: {character.outfit}")
    print(f"  Dance:  {character.dance_style} - signature move: {character.signature_move}")
    print(f"  Story:  {character.mini_story}")
    print(f"\nSaved to {folder}/  (character.json and video_prompts.txt)")


if __name__ == "__main__":
    main()
