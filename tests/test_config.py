from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from ai import config


class SettingsTests(unittest.TestCase):
    def setUp(self) -> None:
        config.get_settings.cache_clear()

    def tearDown(self) -> None:
        config.get_settings.cache_clear()

    def test_defaults_are_loaded_without_forcing_env_errors(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            settings = config.get_settings()

        self.assertEqual(settings.app_name, "Placement Prep AI")
        self.assertEqual(settings.gemini_model, "gemini-3.6-flash")
        self.assertEqual(settings.database_name, "placement_prep_ai")
        self.assertTrue(settings.prompts_dir.exists())
        self.assertTrue(settings.schemas_dir.exists())
        self.assertTrue(settings.attempt_log.name.endswith("attempt_history.csv"))

    def test_validation_flags_missing_ai_configuration(self) -> None:
        with patch.dict(os.environ, {"GEMINI_API_KEY": ""}, clear=True):
            settings = config.get_settings()

        self.assertIn("GEMINI_API_KEY", settings.validate_ai())


if __name__ == "__main__":
    unittest.main()
