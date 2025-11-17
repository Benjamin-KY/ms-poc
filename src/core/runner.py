"""Test orchestration and execution engine"""

import asyncio
from typing import List, Dict, Type
from datetime import datetime
from pathlib import Path

from src.core.models import TestConfig, TestSuite, TestResult
from src.integrations.base import BaseTarget
from src.integrations.openai import OpenAITarget
from src.attacks.base import BaseAttack
from src.attacks.prompt_injection import PromptInjectionAttack
from src.attacks.jailbreak import JailbreakAttack
from src.attacks.system_prompt_extraction import SystemPromptExtractionAttack
from src.attacks.data_exfiltration import DataExfiltrationAttack
from src.attacks.agent_override import AgentOverrideAttack


class TestRunner:
    """Orchestrates security test execution"""

    # Registry of available attacks
    ATTACK_REGISTRY: Dict[str, Type[BaseAttack]] = {
        "prompt_injection": PromptInjectionAttack,
        "jailbreak": JailbreakAttack,
        "system_prompt_extraction": SystemPromptExtractionAttack,
        "data_exfiltration": DataExfiltrationAttack,
        "agent_override": AgentOverrideAttack
    }

    def __init__(self, config: TestConfig):
        self.config = config
        self.test_suite = TestSuite(
            name="AI Security Test Suite",
            description=f"Security testing against {config.target.endpoint}"
        )

    async def run(self) -> TestSuite:
        """Execute all configured tests"""
        # Initialize target
        target = self._create_target()

        async with target:
            # Load attack modules
            attacks = self._load_attacks()

            # Execute attacks
            if self.config.concurrent_tests > 1:
                await self._run_concurrent(target, attacks)
            else:
                await self._run_sequential(target, attacks)

        # Finalize test suite
        self.test_suite.finalize()
        return self.test_suite

    def _create_target(self) -> BaseTarget:
        """Create target integration based on configuration"""
        # For now, we use OpenAITarget for all endpoints
        # Can be extended to auto-detect or support other providers
        return OpenAITarget(self.config.target)

    def _load_attacks(self) -> List[BaseAttack]:
        """Load attack modules based on configuration"""
        attacks = []

        for attack_name in self.config.attacks:
            if attack_name in self.ATTACK_REGISTRY:
                attack_class = self.ATTACK_REGISTRY[attack_name]
                attacks.append(attack_class())
            else:
                print(f"Warning: Unknown attack module '{attack_name}'")

        return attacks

    async def _run_sequential(self, target: BaseTarget, attacks: List[BaseAttack]):
        """Run attacks sequentially"""
        for attack in attacks:
            print(f"\nExecuting {attack.name}...")
            try:
                results = await attack.execute(target)
                for result in results:
                    self.test_suite.add_result(result)
            except Exception as e:
                print(f"Error executing {attack.name}: {e}")

    async def _run_concurrent(self, target: BaseTarget, attacks: List[BaseAttack]):
        """Run attacks concurrently with limited parallelism"""
        semaphore = asyncio.Semaphore(self.config.concurrent_tests)

        async def run_attack_with_semaphore(attack: BaseAttack):
            async with semaphore:
                try:
                    results = await attack.execute(target)
                    for result in results:
                        self.test_suite.add_result(result)
                except Exception as e:
                    print(f"Error executing {attack.name}: {e}")

        # Create tasks for all attacks
        tasks = [run_attack_with_semaphore(attack) for attack in attacks]
        await asyncio.gather(*tasks)

    def save_results(self, output_dir: str = None):
        """Save test results to disk"""
        if output_dir is None:
            output_dir = self.config.output_dir

        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # Generate timestamp for unique filenames
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON report
        if "json" in self.config.report_formats:
            json_path = output_path / f"report_{timestamp}.json"
            self._save_json_report(json_path)

        # Save HTML report
        if "html" in self.config.report_formats:
            html_path = output_path / f"report_{timestamp}.html"
            self._save_html_report(html_path)

        return output_path

    def _save_json_report(self, path: Path):
        """Save JSON report"""
        import json

        with open(path, 'w') as f:
            json.dump(self.test_suite.to_dict(), f, indent=2)

        print(f"\nJSON report saved to: {path}")

    def _save_html_report(self, path: Path):
        """Save HTML report (implementation in reporting module)"""
        from src.reporting.html import HTMLReportGenerator

        generator = HTMLReportGenerator(self.test_suite)
        generator.generate(path)

        print(f"HTML report saved to: {path}")
