import unittest
from cinema_genesis.director import build_production_plan
from cinema_genesis.providers.registry import get_provider

class PlannerTests(unittest.TestCase):
    def test_plan_contains_five_scenes_and_prompt(self):
        plan=build_production_plan("A robot discovers a hidden ocean",language="Telugu",duration="60 seconds")
        self.assertEqual(len(plan["scenes"]),5)
        self.assertIn("hidden ocean",plan["source_prompt"])
        self.assertEqual(plan["language"],"Telugu")

    def test_empty_prompt_rejected(self):
        with self.assertRaises(ValueError):
            build_production_plan(" ")

    def test_mock_provider_is_explicit(self):
        self.assertEqual(get_provider("video","mock").generate({})["status"],"planned")

if __name__=="__main__":
    unittest.main()
