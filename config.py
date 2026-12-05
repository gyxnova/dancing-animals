"""Settings for the whole project. Change things here, not in the other files."""

# Gemini text model used to invent characters and write prompts.
# If Google renames models, update this one line.
TEXT_MODEL = "gemini-3.7-flash"

# Your channel's fixed look, so every video feels like the same brand
# even though the character is new each day.
CHANNEL_STYLE = (
    "Bright, colorful 3D animated style like a modern family animation film, "
    "soft studio lighting, clean simple background with a glowing dance floor, "
    "vertical 9:16 framing, full body of the character always visible"
)

# Intro line shown on screen at the start of every video.
INTRO_LINE = "Today's dancer is..."

# How many clips make one video (each AI clip is usually about 8 seconds).
CLIPS_PER_VIDEO = 3
SECONDS_PER_CLIP = 8

# Files where the project keeps its memory.
CHARACTERS_FILE = "data/characters.json"
OUTPUT_FOLDER = "output"

# Famous characters we must never copy. Add more any time.
BANNED_NAMES = [
    "mickey", "minnie", "donald", "goofy", "pluto", "bugs bunny", "daffy",
    "tom and jerry", "tom", "jerry", "garfield", "snoopy", "winnie", "pooh",
    "tigger", "simba", "nala", "timon", "pumbaa", "stitch", "pikachu",
    "sonic", "peppa", "shrek", "donkey", "puss in boots", "kung fu panda",
    "po", "dory", "nemo", "scrat", "sid", "manny", "madagascar", "alex",
    "marty", "gloria", "melman", "kowalski", "skipper", "olaf", "sven",
    "bluey", "bingo", "scooby", "baloo", "bagheera", "zootopia", "judy hopps",
    "nick wilde", "hello kitty", "kung fu", "minion", "paddington", "rocket",
    "sing", "gunter", "buster moon", "toothless", "chip", "dale",
]

# A new character is rejected if its look is this similar (0 to 1) to an old one.
SIMILARITY_LIMIT = 0.75
