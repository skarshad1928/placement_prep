from __future__ import annotations

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from ai.gemini_client import GeminiQuestionService
from ai.models import PromptBundle, QuestionGenerationRequest


class _FakeResponse:
    def __init__(self, payload: dict):
        self.text = json.dumps(payload)


class _FakeModels:
    def __init__(self, payload: dict):
        self.payload = payload
        self.calls: list[dict] = []

    def generate_content(self, **kwargs):
        self.calls.append(kwargs)
        return _FakeResponse(self.payload)


class _FakeClient:
    def __init__(self, payload: dict):
        self.models = _FakeModels(payload)


class GeminiQuestionServiceTests(unittest.TestCase):
    def test_generate_question_merges_ai_payload_with_metadata(self) -> None:
        payload = {
            "exam_patterns": ["TCS NQT", "Amazon"],
            "company_level": "Campus Mixed",
            "section": "Aptitude",
            "topic": "Probability",
            "subtopic": "Conditional Probability",
            "difficulty": "Medium",
            "question_type": "MCQ",
            "question": "A bag has 3 red and 2 blue balls. What is the probability of drawing a red ball?",
            "options": {
                "A": "1/5",
                "B": "2/5",
                "C": "3/5",
                "D": "4/5"
            },
            "correct_answer": "C",
            "correct_option_text": "3/5",
            "solution": "There are 5 balls in total and 3 are red, so the probability is 3/5.",
            "shortcut": "Count favorable outcomes over total outcomes.",
            "formula_used": ["Probability = favorable outcomes / total outcomes"],
            "common_mistakes": ["Using blue balls in the numerator"],
            "expected_time_seconds": 45,
            "marks": 1,
            "tags": ["probability", "easy-counting"]
        }

        with TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            system_prompt = temp_path / "system.txt"
            generate_prompt = temp_path / "generate.txt"
            schema_path = temp_path / "schema.json"

            system_prompt.write_text("System prompt", encoding="utf-8")
            generate_prompt.write_text(
                "Topic={topic}; Difficulty={difficulty}; Recent={recent_question_summaries}",
                encoding="utf-8",
            )
            schema_path.write_text("{}", encoding="utf-8")

            settings = type(
                "SettingsStub",
                (),
                {
                    "gemini_api_key": "test-key",
                    "gemini_model": "gemini-2.5-flash-lite",
                    "generation_schema_path": schema_path,
                },
            )()
            fake_client = _FakeClient(payload)
            service = GeminiQuestionService(settings=settings, client=fake_client)
            request = QuestionGenerationRequest(
                section="Aptitude",
                topic="Probability",
                difficulty="Medium",
                session=4,
                question_number=7,
                exam_patterns=["TCS NQT", "Amazon"],
                recent_question_summaries=["Probability / Basics: urn model"],
            )

            question = service.generate_question(
                request=request,
                prompt_bundle=PromptBundle(
                    system_prompt_path=str(system_prompt),
                    generation_prompt_path=str(generate_prompt),
                ),
            )

        self.assertEqual(question.session, 4)
        self.assertEqual(question.question_number, 7)
        self.assertEqual(question.correct_answer, "C")
        self.assertEqual(question.correct_option_text, "3/5")
        self.assertEqual(question.status, "generated")
        self.assertEqual(question.options["C"], "3/5")
        self.assertIn("Probability", fake_client.models.calls[0]["contents"])


if __name__ == "__main__":
    unittest.main()
