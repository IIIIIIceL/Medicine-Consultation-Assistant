"""Verify module interfaces exist without executing unfinished features."""

import unittest
from unittest.mock import patch

import numpy as np

from app import agent, llm, main, rag, safety, tools


class ScaffoldTest(unittest.TestCase):
    def test_module_interfaces(self) -> None:
        for entry in (
            main.main,
            agent.run_agent,
            llm.generate,
            rag.retrieve,
            safety.validate_response,
            tools.lookup_medication,
            tools.lookup_interactions,
            tools.create_reminder,
        ):
            self.assertTrue(callable(entry))

    @patch("app.memory.get_model")
    @patch("app.agent.generate", side_effect=["第一轮回答", "第二轮回答"])
    def test_session_memory(self, generate, get_model):
        get_model.return_value.encode.return_value = np.array([[1., 0.]])
        with patch("app.agent.rewrite_query", side_effect=["测试药品A", "测试药品A的禁忌"]), patch("builtins.input", side_effect=["测试药品A", "它呢", "exit"]), patch("builtins.print"):
            main.main()

        self.assertEqual(get_model.return_value.encode.call_count, 3)
        self.assertEqual(get_model.return_value.encode.call_args_list[1].args[0], ["测试药品A的禁忌"])
        first, second = generate.call_args_list
        self.assertIn("【历史记忆】\n无", first.args[0][-1]["content"])
        prompt = second.args[0][-1]["content"]
        self.assertIn("测试药品A", prompt)
        self.assertIn("第一轮回答", prompt)
        self.assertIn("[资料1]", prompt)
        self.assertIn("【用户问题】它呢", prompt)


if __name__ == "__main__":
    unittest.main()
