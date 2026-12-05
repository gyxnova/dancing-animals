# Dancing Animals – Step 2: Character Generator

Every day this creates a **brand-new, original cartoon animal** and writes
ready-to-use prompts for an AI video model, timed to your trending song's tempo.

## What it does
1. You give it the song name and BPM (speed).
2. Gemini invents a new character: name, animal, look, outfit, dance style, signature move, tiny story.
3. The code blocks repeated names, look-alikes of past characters, and famous characters (Disney, Pokemon, etc.).
4. It saves 3 video prompts (8 seconds each) with the same character description in each, so the character looks consistent.

## One-time setup

1. **Install Python 3.10 or newer** from https://www.python.org/downloads/
   (on Windows, tick "Add Python to PATH" during install).
2. **Open a terminal in this folder** and install the libraries:
   ```
   pip install -r requirements.txt
   ```
3. **Get a free Gemini API key** at https://aistudio.google.com/apikey
4. **Set the key** (do this in each new terminal, or add it to your system environment variables):
   - Windows (PowerShell): `$env:GEMINI_API_KEY="your-key-here"`
   - Mac/Linux: `export GEMINI_API_KEY="your-key-here"`

   Never share this key or upload it to GitHub.

## Daily use

Find the song's BPM by searching "<song name> BPM" (e.g. on songbpm.com), then:
```
python main.py --song "Song Name" --bpm 120
```
Test without an API key:
```
python main.py --song "Test" --bpm 120 --mock
```

## Output
- `output/<date>/character.json` – the character's details
- `output/<date>/video_prompts.txt` – the 3 clip prompts for the video model
- `data/characters.json` – every character ever made (this is how repeats are blocked; don't delete it)

## Customize (in config.py)
- `CHANNEL_STYLE` – your channel's fixed visual look
- `INTRO_LINE` – the on-screen opening line
- `BANNED_NAMES` – add famous characters to block
- `TEXT_MODEL` – change if Google renames the model

## Next step
Step 4 (video generation) will send `video_prompts.txt` to the AI video model
automatically and download the clips.
