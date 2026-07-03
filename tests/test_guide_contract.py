import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8")


def all_md():
    paths = [ROOT / "README.md", ROOT / "AGENTS.md"]
    paths += sorted((ROOT / "docs").glob("*.md"))
    paths += sorted((ROOT / "roles").glob("*.md"))
    return "\n\n".join(read(p) for p in paths if p.exists())


class GuideContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = all_md()
        cls.readme = read(ROOT / "README.md")
        cls.research = read(ROOT / "docs" / "research.md")

    def test_required_files_exist(self):
        required = [
            "README.md",
            "AGENTS.md",
            "docs/research.md",
            "docs/team-topologies.md",
            "docs/validation.md",
            "roles/scout.md",
            "roles/proposer.md",
            "roles/adversarial-reviewer.md",
            "roles/supportive-reviewer.md",
            "roles/verifier.md",
            "roles/patch-worker.md",
            "roles/test-worker.md",
            "roles/integrator.md",
            "tests/test_guide_contract.py",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).exists(), rel)

    def test_research_window_present(self):
        self.assertIn("2026-06-03 through 2026-07-03", self.text)

    def test_github_ranked_sources_present(self):
        for repo in [
            "obra/superpowers",
            "langgenius/dify",
            "crewAIInc/crewAI",
            "langchain-ai/langgraph",
            "openai/openai-agents-python",
            "promptfoo/promptfoo",
        ]:
            self.assertIn(repo, self.research)

    def test_youtube_view_counts_present(self):
        for views in ["110389", "57249", "31288", "14019"]:
            self.assertIn(views, self.research)

    def test_source_hierarchy_present(self):
        for phrase in ["Official docs", "GitHub", "Survey", "YouTube", "Reddit"]:
            self.assertIn(phrase, self.text)

    def test_default_team_roles_present(self):
        for role in ["Orchestrator", "Scout", "Proposer", "Adversarial Reviewer", "Supportive Reviewer", "Verifier"]:
            self.assertIn(role, self.readme)

    def test_topologies_present(self):
        for topology in ["Solo Orchestrator", "Fast Loop", "Decision Board", "Implementation Pod", "Research Council"]:
            self.assertIn(topology, self.text)

    def test_role_packets_present(self):
        for field in ["claim", "evidence", "approval", "final_gate", "accepted_feedback"]:
            self.assertIn(field, self.text)

    def test_no_universal_token_savings_claim(self):
        self.assertIn("Do not promise token savings for every multi-agent run", self.text)
        for pattern in [
            r"\bmulti-agent teams always save tokens\b",
            r"\bsubagents always save tokens\b",
            r"\bguaranteed token savings\b",
        ]:
            self.assertNotRegex(self.text.lower(), pattern)

    def test_validation_checklist_present(self):
        for item in ["Source Validation", "Team Validation", "Evidence Validation", "Cost Validation", "Safety Validation"]:
            self.assertIn(item, self.text)

    def test_no_placeholders_or_mojibake(self):
        for bad in ["TODO", "TBD", "FIXME", "<placeholder>", "\ufffd"]:
            self.assertNotIn(bad, self.text)

    def test_minimum_source_links(self):
        links = re.findall(r"https?://[^\s)]+", self.text)
        self.assertGreaterEqual(len(links), 8)


if __name__ == "__main__":
    unittest.main()
