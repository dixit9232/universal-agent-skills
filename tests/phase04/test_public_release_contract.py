"""Draft public release contract and empty approved-scope checks."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class PublicReleaseContractTests(unittest.TestCase):
    def setUp(self):
        self.scope = load("docs/public-release-scope.json")
        self.registry = load("registry/registry.json")
        self.adapters = load("installer/agents.json")["agents"]
        self.readiness = load("docs/r01-release-readiness.json")

    def test_approved_scope_is_empty_and_blocks_publication(self):
        scope = self.scope
        self.assertEqual(scope["status"], "DRAFT - NOT APPROVED")
        self.assertEqual(scope["decision"], "NO-GO")
        self.assertIs(scope["publication_authorized"], False)
        self.assertEqual(scope["channel"], "NONE")
        self.assertEqual(scope["approved_release_skill_ids"], [])
        self.assertEqual(scope["approved_agents"], [])
        self.assertEqual(scope["approved_platforms"], [])
        self.assertIs(scope["public_preview_approved"], False)
        self.assertIs(scope["candidate_scope"]["draft_skills_in_public_scope"], False)
        self.assertEqual(scope["candidate_scope"]["release_path"], "STABLE_ONLY")
        self.assertEqual(scope["artifacts"],
                         {"package": "NOT BUILT", "tag": "NOT CREATED", "publication": "NONE"})
        self.assertEqual(scope["approval"]["owner"], "NOT RECORDED")
        self.assertIsNone(scope["approval"]["approved_at"])
        self.assertEqual(scope["approval"]["evidence"], [])
        self.assertTrue(all(value == "NOT RECORDED" for key, value in scope["approval"].items()
                            if key not in ("approved_at", "evidence")))
        for gate in ("explicit_owner_approval", "publication_authorization",
                     "rights_and_notices", "target_behavior_evidence"):
            self.assertEqual(scope["gates"][gate], "HOLD")
        for gate in ("packaging_and_artifact_verification", "native_agent_discovery",
                     "exact_candidate_cross_platform_ci", "security_specialist_review"):
            self.assertEqual(scope["gates"][gate], "NOT RUN")

    def test_candidate_scope_matches_draft_registry_and_adapters(self):
        candidate = self.scope["candidate_scope"]
        registry_ids = [row["id"] for row in self.registry["skills"]]
        self.assertEqual(candidate["skill_ids"], registry_ids)
        self.assertEqual(len(candidate["skill_ids"]), 12)
        self.assertTrue(all(row["maturity"] == "draft" for row in self.registry["skills"]))
        self.assertEqual(sum(len(row.get("required_dependencies", [])) for row in self.registry["skills"]), 7)
        self.assertEqual(sum(len(row.get("conditional_dependencies", [])) for row in self.registry["skills"]), 1)
        required = candidate["required_dependency_edges"]
        conditional = candidate["conditional_dependency_edges"]
        self.assertEqual((required, conditional), (7, 1))
        self.assertEqual(candidate["validated_required_edges"], 0)

        adapter_docs = {row["id"]: row["documentation"] for row in self.adapters}
        supported = candidate["supported_agents"]
        experimental = candidate["experimental_agents"]
        self.assertEqual([row["id"] for row in supported],
                         ["universal", "codex", "claude", "copilot"])
        self.assertEqual(set(adapter_docs), {row["id"] for row in supported + experimental})
        for row in supported:
            self.assertEqual(adapter_docs[row["id"]], "documented")
            self.assertEqual(row["documentation"], "documented")
            self.assertEqual(row["native_discovery"], "NOT RUN")
        for row in experimental:
            self.assertNotEqual(adapter_docs[row["id"]], "documented")
            self.assertEqual(row["documentation"], adapter_docs[row["id"]])
            self.assertEqual(row["native_discovery"], "NOT RUN")

        platforms = candidate["platforms"]
        self.assertEqual({(row["os"], row["arch"], row["python"]) for row in platforms},
                         {("Linux", "x86_64", "3.13.x"), ("macOS", "arm64", "3.13.x"),
                          ("Windows", "x86_64", "3.13.x")})
        self.assertTrue(all(row["state"] == "QUALIFICATION TARGET" for row in platforms))

    def test_contract_draft_agrees_with_readiness_and_does_not_authorize(self):
        readiness = self.readiness
        scope = self.scope
        self.assertEqual(scope["decision"], readiness["decision"])
        self.assertEqual(scope["publication_authorized"], readiness["publication_authorized"])
        self.assertEqual(scope["approved_release_skill_ids"], readiness["release_skill_ids"])
        self.assertEqual(scope["target_version"], readiness["target_version"])
        self.assertEqual(scope["current_version"], readiness["current_version"])
        self.assertEqual(readiness["gates"]["packaging"], "NOT RUN")
        self.assertEqual(readiness["gates"]["stable_release"], "HOLD")
        record = readiness["public_release_contract"]
        self.assertEqual(record["contract"], "public-release-contract.md")
        self.assertEqual(record["scope"], "public-release-scope.json")
        self.assertEqual(record["decision"], "NO-GO")
        self.assertIs(record["publication_authorized"], False)
        self.assertEqual(record["approved_release_skill_ids"], [])
        self.assertIs(record["public_preview_approved"], False)
        self.assertEqual(record["packaging"], "NOT RUN")
        self.assertEqual(record["publication"], "NONE")
        self.assertTrue((ROOT / "docs" / record["contract"]).is_file())
        self.assertTrue((ROOT / "docs" / record["scope"]).is_file())
        contract = (ROOT / "docs/public-release-contract.md").read_text(encoding="utf-8")
        for phrase in ("DRAFT — NOT APPROVED OR ADOPTED", "NO-GO", "approved public scope is **empty**",
                       "publication_authorized", "Stable-only".lower()):
            self.assertIn(phrase, contract)


if __name__ == "__main__":
    unittest.main()
