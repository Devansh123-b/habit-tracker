from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List


@dataclass
class Habit:
    name: str
    times_done: int = 0

    def to_dict(self) -> dict[str, object]:
        return asdict(self)

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "Habit":
        return cls(
            name=str(payload.get("name", "")),
            times_done=int(payload.get("times_done", 0)),
        )


class HabitTracker:
    def __init__(self, data_file: Path | None = None) -> None:
        base_dir = Path(__file__).resolve().parent
        self.data_file = data_file or base_dir / "habits.json"

    def load_habits(self) -> List[Habit]:
        if not self.data_file.exists() or self.data_file.stat().st_size == 0:
            return []

        with self.data_file.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)

        if not isinstance(payload, list):
            return []

        return [Habit.from_dict(item) for item in payload if isinstance(item, dict)]

    def save_habits(self, habits: List[Habit]) -> None:
        with self.data_file.open("w", encoding="utf-8") as handle:
            json.dump([habit.to_dict() for habit in habits], handle, indent=2)

    def add_habit(self, name: str, habits: List[Habit]) -> Habit:
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Habit name cannot be empty.")

        habit = Habit(name=cleaned_name)
        habits.append(habit)
        self.save_habits(habits)
        return habit

    def mark_done(self, choice: int, habits: List[Habit]) -> Habit:
        if not 1 <= choice <= len(habits):
            raise IndexError("That habit does not exist.")

        habit = habits[choice - 1]
        habit.times_done += 1
        self.save_habits(habits)
        return habit

    def delete_habit(self, choice: int, habits: List[Habit]) -> Habit:
        if not 1 <= choice <= len(habits):
            raise IndexError("That habit does not exist.")

        removed = habits.pop(choice - 1)
        self.save_habits(habits)
        return removed
