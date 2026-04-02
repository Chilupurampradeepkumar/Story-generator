import random
from textwrap import fill

# Optional: install colorama for colored output
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR = True
except:
    COLOR = False

# Simple ASCII "pictures"
SCENES = {
    "forest": r"""
      🌲🌲🌲
     🌲🌳🌲🌳
      🌲🌲🌲
    """,
    "castle": r"""
      🏰
     |==|
     |  |
    """,
    "space": r"""
      ✨   🌍   🚀
    """,
}

characters = [
    "a brave knight",
    "a curious child",
    "an alien explorer",
    "a mischievous cat",
    "a time-traveling scientist"
]

settings = ["forest", "castle", "space"]

goals = [
    "find a hidden treasure",
    "save a lost friend",
    "discover a secret portal",
    "solve an ancient mystery",
    "escape a dangerous trap"
]

twists = [
    "everything was an illusion",
    "they discovered a hidden power",
    "they were actually the villain",
    "time suddenly reversed",
    "it was a dream within a dream"
]

extra_events = [
    "met a strange old guide",
    "faced a terrifying monster",
    "got lost in a mysterious path",
    "found clues written in ancient symbols",
    "had to make a difficult decision",
    "discovered a magical object",
    "encountered unexpected danger",
    "uncovered a shocking secret"
]


def generate_long_story():
    char = random.choice(characters)
    setting = random.choice(settings)
    goal = random.choice(goals)
    twist = random.choice(twists)

    story = []

    # Introduction
    story.append(f"Once upon a time, {char} lived in a {setting}. Life seemed normal, but deep inside, they always felt that something extraordinary was waiting to happen.")

    story.append(f"One day, everything changed. They decided to {goal}. This decision would take them on a journey far beyond their imagination.")

    # Build a long middle with random events
    for _ in range(10):
        event = random.choice(extra_events)
        story.append(f"During the journey, they {event}. This moment changed their path and made things more challenging.")

    story.append(f"As the journey continued, the challenges became harder. Doubt and fear started to grow, but courage pushed them forward.")

    # Climax
    story.append(f"Finally, they reached the most critical moment of their adventure. Everything depended on one final choice.")

    # Ending
    story.append(f"In the end, {twist}. The journey changed them forever, and nothing was ever the same again.")

    return "\n\n".join(story), setting


def display_story():
    story, setting = generate_long_story()

    print("\n" + "="*60)

    if COLOR:
        print(Fore.CYAN + "✨ LONG RANDOM STORY ✨" + Style.RESET_ALL)
    else:
        print("✨ LONG RANDOM STORY ✨")

    print("="*60)

    # Show ASCII "picture"
    print(SCENES.get(setting, ""))

    # Print story (wrapped like a page)
    print(fill(story, width=80))

    print("="*60 + "\n")


if __name__ == "__main__":
    while True:
        display_story()
        choice = input("Generate another story? (y/n): ")
        if choice.lower() != 'y':
            print("Goodbye! 👋")
            break