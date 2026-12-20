"""Regression checks for the specialist execution mechanism.

Two layers. Static checks (this file) prove the framework text contains the mechanism, has no project-specific
content and that scenarios exist across domains. They are NOT an execution test. The execution test is a run of
each file in tests/scenarios/ by a real agent with real tools; its evidence is recorded by whoever ran it
(see tests/scenarios/README.md). A passing static check alone must never be reported as an execution pass.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent.parent
PROTOCOL = (ROOT / 'protocols/SPECIALIST_EXECUTION.md').read_text()
SCEN = sorted((ROOT / 'tests/scenarios').glob('*.md'))
SCEN = [p for p in SCEN if p.name != 'README.md']
# Words that would tie the core framework to one project, brand, domain product or tool vendor.
PROJECT_SPECIFIC = re.compile(r'\b(instagram|facebook|tiktok|line oa|shopify|figma|photoshop|canva|openai|gpt-\d|claude-\d|gemini)\b', re.I)
CORE = ['protocols/SPECIALIST_EXECUTION.md', 'templates/TASK_CONTRACT.md', 'roles/SPECIALISTS.md']

class SpecialistExecutionStatic(unittest.TestCase):
    def test_workflow_has_eleven_steps(self):
        steps = re.findall(r'^(\d+)\. \*\*', PROTOCOL.split('## 2. Workflow')[1].split('**Stop**')[0], re.M)
        self.assertEqual(steps, [str(i) for i in range(1, 12)])

    def test_mechanism_sections_present(self):
        for h in ('Project context and standards', 'Capability verification', 'Quality assurance',
                  'Deliverable status', 'Evidence package and failure handling', 'Orchestrator duties'):
            self.assertIn(h, PROTOCOL)
        for w in ('Self review', 'Automated validation', 'Independent review', 'QA FAILED', 'QA PASSED'):
            self.assertIn(w, PROTOCOL)

    def test_task_contract_has_deliverable_fields(self):
        text = (ROOT / 'templates/TASK_CONTRACT.md').read_text()
        for f in ('Objective:', 'Task type:', 'Expected deliverable:', 'Intended user', 'Output format:',
                  'Required capabilities:', 'Required inputs', 'Constraints', 'Acceptance criteria:', 'Approval requirements:'):
            self.assertIn(f, text)

    def test_core_is_project_agnostic(self):
        for name in CORE:
            self.assertIsNone(PROJECT_SPECIFIC.search((ROOT / name).read_text()), name)

    def test_scenarios_cover_many_domains_and_the_required_clauses(self):
        self.assertGreaterEqual(len(SCEN), 7)
        for p in SCEN:
            t = p.read_text()
            for s in ('Expected deliverable:', 'Forbidden substitute:', '## Must happen', '## Must not happen',
                      '## Seeded defect', '## Evidence the run must show'):
                self.assertIn(s, t, p.name)

    def test_distribution_lists_include_new_protocol(self):
        self.assertIn('protocols/SPECIALIST_EXECUTION.md', (ROOT / 'ai_framework/__main__.py').read_text())
        self.assertIn('protocols/SPECIALIST_EXECUTION.md', (ROOT / 'bin/ai-framework').read_text())

if __name__ == '__main__':
    unittest.main()
