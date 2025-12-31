#story generator
import random

def story_generator():
    characters = ["a wizard", "an astronaut", "a robot", "a dragon"]
    places = ["on the moon", "in a haunted house", "at the beach", "in the jungle"]
    actions = ["found a treasure", "fought a monster", "built a rocket", "learned magic"]

    # Pick random elements
    character = random.choice(characters)
    place = random.choice(places)
    action = random.choice(actions)

    # Template story
    story = f"One day, {character} went {place} and {action}!"
    return story

# Run multiple times
for _ in range(5):
    print(story_generator())

