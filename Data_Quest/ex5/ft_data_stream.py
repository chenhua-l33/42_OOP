from typing import Generator
import random


def gen_event(players: list[str],
              actions: list[str]) -> Generator[tuple[str, str], None, None]:
    while True:
        yield random.choice(players), random.choice(actions)


def consume_event(events: list[tuple[str, str]]) -> Generator[
        tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        event = events[index]
        events[:] = events[:index] + events[index + 1:]
        yield event


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    actions = ["run", "eat", "sleep", "grab",
               "move", "climb", "swim", "release"]
    players = ["alice", "bob", "charlie", "dylan"]
    event = gen_event(players, actions)
    for i in range(1000):
        player, action = next(event)
        print(f"Event {i}, Player {player} did action {action}")
    events = [next(gen_event(players, actions)) for _ in range(10)]
    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
