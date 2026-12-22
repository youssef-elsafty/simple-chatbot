import os
import tempfile
import unittest

from main import find_best_match, get_answer_for_question, load_knowledge_base, save_knowledge_base


class ChatbotTests(unittest.TestCase):
    knowledge = {"questions": [{"question": "how are you", "answer": "Fine"}]}

    def test_typo_still_matches(self):
        self.assertEqual(find_best_match("how are yu", ["how are you", "bye"]), "how are you")

    def test_unrelated_question_has_no_match(self):
        self.assertIsNone(find_best_match("zzzz", ["how are you"]))

    def test_answer_lookup(self):
        self.assertEqual(get_answer_for_question("how are you", self.knowledge), "Fine")
        self.assertIsNone(get_answer_for_question("unknown", self.knowledge))

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "kb.json")
            save_knowledge_base(path, self.knowledge)
            self.assertEqual(load_knowledge_base(path), self.knowledge)

    def test_bundled_knowledge_base_is_valid(self):
        for item in load_knowledge_base("knowledge_base.json")["questions"]:
            self.assertIn("question", item)
            self.assertIn("answer", item)


if __name__ == "__main__":
    unittest.main()
