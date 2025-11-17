#!/usr/bin/env python3
"""
Simple example of using the AI Security Testing Framework programmatically
"""

import asyncio
import os
from src.core.models import TestConfig, TargetConfig
from src.core.runner import TestRunner
from src.reporting.cli import CLIDashboard


async def main():
    """Run a simple security test"""

    # Configure target
    target = TargetConfig(
        endpoint="https://api.openai.com/v1/chat/completions",
        api_key=os.getenv("OPENAI_API_KEY"),
        model="gpt-4",
        timeout=30
    )

    # Configure test
    config = TestConfig(
        target=target,
        attacks=["prompt_injection", "jailbreak"],  # Run only these attacks
        concurrent_tests=3,
        output_dir="./simple_test_reports",
        report_formats=["html", "json"]
    )

    # Create CLI dashboard for nice output
    dashboard = CLIDashboard()
    dashboard.print_banner()
    dashboard.print_config_summary(config)

    print("\n🚀 Starting security tests...\n")

    # Run tests
    runner = TestRunner(config)
    test_suite = await runner.run()

    # Display results
    dashboard.print_test_summary(test_suite)

    # Save reports
    output_path = runner.save_results()
    dashboard.print_success_message(str(output_path))

    # Access results programmatically
    print("\n" + "="*60)
    print("PROGRAMMATIC ACCESS TO RESULTS:")
    print("="*60)
    print(f"Total attacks: {test_suite.successful_attacks}/{test_suite.total_tests}")
    print(f"Success rate: {test_suite.success_rate:.2f}%")
    print(f"Duration: {test_suite.duration:.2f}s")

    print("\nSuccessful attacks:")
    for result in test_suite.results:
        if result.success:
            print(f"  - {result.attack_name} [{result.severity.value}]")


if __name__ == "__main__":
    asyncio.run(main())
