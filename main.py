"""Planet Square - a lightweight story-driven CLI prototype."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable
import textwrap
import time


@dataclass(frozen=True)
class Level:
    number: int
    title: str
    objective: str
    story_beat: str


class StoryAnimator:
    def __init__(self, lines: Iterable[str], delay_seconds: float = 0.6) -> None:
        self.lines = list(lines)
        self.delay_seconds = delay_seconds

    def play(self) -> None:
        for line in self.lines:
            print(line)
            time.sleep(self.delay_seconds)


class PlanetSquareGame:
    def __init__(self) -> None:
        self.levels = (
            Level(
                number=1,
                title="Crash Landing",
                objective="Survey the crash site and recover the ship's core.",
                story_beat=(
                    "A circle pilot drifts through the stars, lost after a hyperdrive glitch."
                ),
            ),
            Level(
                number=2,
                title="Future Echoes",
                objective="Decode the ancient signals from Planet Square.",
                story_beat=(
                    "Planet Square glows with geometry from the future of Planet Circle."
                ),
            ),
            Level(
                number=3,
                title="Rebuild the Navigator",
                objective="Collect power shards to relaunch the ship.",
                story_beat="Fragments of the ship hum with promise and purpose.",
            ),
        )

    def intro(self) -> None:
        intro_lines = [
            "Welcome to Planet Square.",
            "You are a circle pilot who survived a crash landing.",
            "Planet Square is the future of Planet Circle.",
            "Your mission: survive, explore, and find a way home.",
        ]
        StoryAnimator(intro_lines, delay_seconds=0.4).play()

    def play(self) -> None:
        self.intro()
        for level in self.levels:
            self.play_level(level)
        print("\nYou've completed the prototype journey. Thanks for playing!")

    def play_level(self, level: Level) -> None:
        print("\n" + "=" * 40)
        print(f"Level {level.number}: {level.title}")
        print("=" * 40)
        print(textwrap.fill(level.story_beat, width=72))
        print(f"Objective: {level.objective}")
        input("Press Enter to continue...")


if __name__ == "__main__":
    PlanetSquareGame().play()
