"""Verify module interfaces exist without executing unfinished features."""

import unittest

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

    def test_agent_is_explicitly_unimplemented(self) -> None:
        with self.assertRaises(NotImplementedError):
            agent.run_agent("test")


if __name__ == "__main__":
    unittest.main()
