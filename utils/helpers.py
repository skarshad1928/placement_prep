from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from ai.models import PromptBundle


DIFFICULTY_ORDER = ["Easy", "Medium", "Hard"]

PRACTICE_BLUEPRINTS = {
    "aptitude": {
        "title": "Adaptive Aptitude Lab",
        "summary": "Original quant, DI, statistics, and aptitude MCQs aligned to GATE and placement patterns.",
        "section_name": "Aptitude",
        "prompt_attrs": ("aptitude_system_prompt", "aptitude_generate_prompt"),
        "topic_groups": {
            "Quantitative Aptitude": [
                "Number System",
                "Percentages",
                "Profit & Loss",
                "Ratio & Proportion",
                "Averages",
                "Time & Work",
                "Time Speed Distance",
                "Simple Interest",
                "Compound Interest",
                "Algebra",
                "Geometry",
                "Permutation & Combination",
                "Probability",
            ],
            "Data Interpretation": [
                "Tables",
                "Pie Charts",
                "Bar Graphs",
                "Line Graphs",
                "Caselets",
                "Missing Data DI",
            ],
            "Statistics": [
                "Mean",
                "Median",
                "Mode",
                "Weighted Mean",
                "Variance",
                "Standard Deviation",
                "Expected Value",
                "Conditional Probability",
            ],
            "Logical Reasoning": [
                "Seating Arrangement",
                "Blood Relations",
                "Direction Sense",
                "Syllogisms",
                "Series",
                "Puzzles",
            ],
        },
        "default_patterns": [
            "GATE General Aptitude",
            "TCS NQT",
            "Accenture",
            "Infosys",
            "IBM",
            "Amazon",
        ],
    },
    "reasoning": {
        "title": "Reasoning Sprint",
        "summary": "Placement-style reasoning questions that train structure, elimination, and pattern recognition.",
        "section_name": "Reasoning",
        "prompt_attrs": ("reasoning_system_prompt", "reasoning_generate_prompt"),
        "topic_groups": {
            "Logical Reasoning": [
                "Coding-Decoding",
                "Blood Relations",
                "Seating Arrangement",
                "Direction Sense",
                "Calendar",
                "Clock",
                "Syllogism",
                "Statement & Conclusion",
                "Puzzles",
            ],
        },
        "default_patterns": [
            "TCS NQT",
            "Deloitte",
            "Accenture",
            "Capgemini",
            "Infosys",
            "Cognizant",
        ],
    },
    "verbal": {
        "title": "Verbal Precision Studio",
        "summary": "Grammar, vocabulary, and reading-comprehension MCQs tuned to campus placement tests.",
        "section_name": "Verbal",
        "prompt_attrs": ("verbal_system_prompt", "verbal_generate_prompt"),
        "topic_groups": {
            "Verbal Ability": [
                "Reading Comprehension",
                "Sentence Correction",
                "Para Jumbles",
                "Vocabulary",
                "Idioms and Phrases",
                "Error Spotting",
                "Fill in the Blanks",
            ],
        },
        "default_patterns": [
            "TCS NQT",
            "Deloitte",
            "Accenture",
            "Infosys",
            "Wipro",
            "PwC",
        ],
    },
    "coding": {
        "title": "Coding Aptitude Forge",
        "summary": "CS fundamentals and programming-logic MCQs for coding rounds and technical aptitude screening.",
        "section_name": "Coding",
        "prompt_attrs": ("coding_system_prompt", "coding_generate_prompt"),
        "topic_groups": {
            "Programming Fundamentals": [
                "Time Complexity",
                "Arrays",
                "Strings",
                "Recursion",
                "OOP Basics",
                "SQL Basics",
                "Operating Systems",
                "Computer Networks",
            ],
        },
        "default_patterns": [
            "Amazon",
            "IBM",
            "Oracle",
            "Infosys",
            "Accenture",
            "Capgemini",
        ],
    },
}


def load_text_file(path: str | Path) -> str:
    with Path(path).open("r", encoding="utf-8") as handle:
        return handle.read().strip()


def load_json_file(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def ensure_parent_directory(path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)


def get_prompt_bundle(settings, blueprint_key: str) -> "PromptBundle":
    from ai.models import PromptBundle

    blueprint = PRACTICE_BLUEPRINTS[blueprint_key]
    system_attr, generation_attr = blueprint["prompt_attrs"]
    return PromptBundle(
        system_prompt_path=str(getattr(settings, system_attr)),
        generation_prompt_path=str(getattr(settings, generation_attr)),
    )


def flatten_topics(topic_groups: dict[str, list[str]]) -> list[str]:
    flattened: list[str] = []
    for topics in topic_groups.values():
        flattened.extend(topics)
    return flattened


def recommend_difficulty(
    accuracy: float,
    attempts: int,
    current_difficulty: str = "Medium",
) -> str:
    current = current_difficulty if current_difficulty in DIFFICULTY_ORDER else "Medium"
    index = DIFFICULTY_ORDER.index(current)
    if attempts < 3:
        return current
    if accuracy >= 80 and index < len(DIFFICULTY_ORDER) - 1:
        return DIFFICULTY_ORDER[index + 1]
    if accuracy < 50 and index > 0:
        return DIFFICULTY_ORDER[index - 1]
    return current


def build_recent_question_summaries(
    questions: list[dict[str, Any]],
    limit: int = 5,
) -> list[str]:
    summaries: list[str] = []
    for item in questions[:limit]:
        topic = item.get("topic", "Unknown Topic")
        subtopic = item.get("subtopic", "Unknown Subtopic")
        question = str(item.get("question", "")).strip().replace("\n", " ")
        short_question = question[:110] + ("..." if len(question) > 110 else "")
        summaries.append(f"{topic} / {subtopic}: {short_question}")
    return summaries


def summarize_attempts(attempts: list[dict[str, Any]]) -> dict[str, Any]:
    total_attempts = len(attempts)
    correct_attempts = sum(1 for item in attempts if item.get("is_correct") is True)
    accuracy = round((correct_attempts / total_attempts) * 100, 2) if total_attempts else 0.0

    avg_time = 0.0
    if total_attempts:
        time_values = [int(item.get("time_taken_seconds") or 0) for item in attempts]
        avg_time = round(sum(time_values) / total_attempts, 2)

    topic_stats: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"attempts": 0, "correct": 0, "time_taken_seconds": 0}
    )
    difficulty_stats: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"attempts": 0, "correct": 0}
    )

    for item in attempts:
        topic = str(item.get("topic") or "Unknown")
        topic_stats[topic]["attempts"] += 1
        topic_stats[topic]["correct"] += 1 if item.get("is_correct") is True else 0
        topic_stats[topic]["time_taken_seconds"] += int(item.get("time_taken_seconds") or 0)

        difficulty = str(item.get("difficulty") or "Unknown")
        difficulty_stats[difficulty]["attempts"] += 1
        difficulty_stats[difficulty]["correct"] += 1 if item.get("is_correct") is True else 0

    topic_rows: list[dict[str, Any]] = []
    for topic, values in topic_stats.items():
        topic_attempts = values["attempts"]
        topic_accuracy = round((values["correct"] / topic_attempts) * 100, 2)
        topic_rows.append(
            {
                "topic": topic,
                "attempts": topic_attempts,
                "correct": values["correct"],
                "accuracy": topic_accuracy,
                "avg_time_seconds": round(values["time_taken_seconds"] / topic_attempts, 2),
            }
        )
    topic_rows.sort(key=lambda row: (-row["accuracy"], -row["attempts"], row["topic"]))

    difficulty_rows: list[dict[str, Any]] = []
    for difficulty, values in difficulty_stats.items():
        attempt_count = values["attempts"]
        difficulty_rows.append(
            {
                "difficulty": difficulty,
                "attempts": attempt_count,
                "accuracy": round((values["correct"] / attempt_count) * 100, 2),
            }
        )

    strong_topics = [
        row["topic"] for row in topic_rows if row["attempts"] >= 2 and row["accuracy"] >= 80
    ]
    weak_topics = [
        row["topic"] for row in topic_rows if row["attempts"] >= 2 and row["accuracy"] < 50
    ]

    return {
        "attempts": total_attempts,
        "correct": correct_attempts,
        "accuracy": accuracy,
        "average_time_seconds": avg_time,
        "topic_rows": topic_rows,
        "difficulty_rows": difficulty_rows,
        "strong_topics": strong_topics,
        "weak_topics": weak_topics,
    }
