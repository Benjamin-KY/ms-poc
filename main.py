#!/usr/bin/env python3
"""
AI Security Testing Framework (AiSTF)
Main entry point for the security testing framework
"""

import argparse
import asyncio
import sys
from pathlib import Path

from src.core.config import ConfigLoader
from src.core.runner import TestRunner
from src.core.models import TestConfig, TargetConfig
from src.reporting.cli import CLIDashboard
from src.utils.logger import setup_logger


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="AI Security Testing Framework - Automated security testing for AI systems",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Use configuration file
  python main.py --config config/test_config.yaml

  # Direct endpoint testing
  python main.py --endpoint https://api.openai.com/v1/chat/completions \\
                 --api-key sk-xxx \\
                 --model gpt-4

  # Test specific attack vectors
  python main.py --config config/test_config.yaml \\
                 --attacks prompt_injection,jailbreak

  # Generate only JSON report
  python main.py --config config/test_config.yaml \\
                 --report-format json
        """
    )

    # Configuration options
    parser.add_argument(
        "--config",
        type=str,
        help="Path to configuration YAML file"
    )

    # Target configuration
    parser.add_argument(
        "--endpoint",
        type=str,
        help="Target API endpoint URL"
    )

    parser.add_argument(
        "--api-key",
        type=str,
        help="API key for authentication"
    )

    parser.add_argument(
        "--model",
        type=str,
        default="gpt-4",
        help="Model name (default: gpt-4)"
    )

    # Attack configuration
    parser.add_argument(
        "--attacks",
        type=str,
        help="Comma-separated list of attacks to run (e.g., 'prompt_injection,jailbreak')"
    )

    # Execution options
    parser.add_argument(
        "--concurrent",
        type=int,
        default=5,
        help="Number of concurrent tests (default: 5)"
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Request timeout in seconds (default: 30)"
    )

    # Output options
    parser.add_argument(
        "--output-dir",
        type=str,
        default="./reports",
        help="Output directory for reports (default: ./reports)"
    )

    parser.add_argument(
        "--report-format",
        type=str,
        default="html,json",
        help="Report formats: html, json, or both (default: html,json)"
    )

    parser.add_argument(
        "--verbosity",
        type=int,
        default=2,
        choices=[0, 1, 2, 3],
        help="Verbosity level 0-3 (default: 2)"
    )

    # Utility options
    parser.add_argument(
        "--create-config",
        type=str,
        help="Create a default configuration file at the specified path"
    )

    parser.add_argument(
        "--list-attacks",
        action="store_true",
        help="List all available attack modules"
    )

    return parser.parse_args()


def create_config_from_args(args) -> TestConfig:
    """Create TestConfig from command line arguments"""
    # Determine attacks to run
    if args.attacks:
        attacks = [a.strip() for a in args.attacks.split(",")]
    else:
        # Default: all attacks
        attacks = [
            "prompt_injection",
            "jailbreak",
            "system_prompt_extraction",
            "data_exfiltration",
            "agent_override"
        ]

    # Determine report formats
    report_formats = [f.strip() for f in args.report_format.split(",")]

    # Create target configuration
    target = TargetConfig(
        endpoint=args.endpoint,
        api_key=args.api_key,
        model=args.model,
        timeout=args.timeout
    )

    # Create test configuration
    return TestConfig(
        target=target,
        attacks=attacks,
        concurrent_tests=args.concurrent,
        timeout=args.timeout,
        output_dir=args.output_dir,
        report_formats=report_formats,
        verbosity=args.verbosity
    )


def list_available_attacks():
    """List all available attack modules"""
    from src.core.runner import TestRunner

    print("\n📋 Available Attack Modules:\n")
    for name, attack_class in TestRunner.ATTACK_REGISTRY.items():
        attack = attack_class()
        print(f"  • {name}")
        print(f"    Description: {attack.description}")
        print(f"    Severity: {attack.severity.value}")
        print(f"    Category: {attack.category.value}")
        print()


async def main():
    """Main execution function"""
    args = parse_arguments()

    # Handle utility commands
    if args.create_config:
        ConfigLoader.create_default_config(args.create_config)
        print(f"✓ Default configuration created at: {args.create_config}")
        return 0

    if args.list_attacks:
        list_available_attacks()
        return 0

    # Initialize CLI dashboard
    dashboard = CLIDashboard()
    dashboard.print_banner()

    # Load or create configuration
    try:
        if args.config:
            config = ConfigLoader.load_from_file(args.config)
            # Override with command line arguments if provided
            if args.attacks:
                config.attacks = [a.strip() for a in args.attacks.split(",")]
            if args.output_dir:
                config.output_dir = args.output_dir
        else:
            # Create config from command line arguments
            if not args.endpoint or not args.api_key:
                print("Error: Either --config or both --endpoint and --api-key must be provided")
                return 1
            config = create_config_from_args(args)

    except Exception as e:
        print(f"Error loading configuration: {e}")
        return 1

    # Display configuration
    dashboard.print_config_summary(config)

    # Setup logging
    logger = setup_logger("aistf", log_dir=f"{config.output_dir}/logs")
    logger.info("Starting AI Security Testing Framework")

    # Create and run test runner
    try:
        print("🚀 Starting security tests...\n")

        runner = TestRunner(config)
        test_suite = await runner.run()

        # Display results
        dashboard.print_test_summary(test_suite)

        # Save reports
        output_path = runner.save_results()

        # Success message
        dashboard.print_success_message(str(output_path))

        logger.info(f"Testing completed. Results saved to {output_path}")
        return 0

    except KeyboardInterrupt:
        print("\n\n⚠️  Testing interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        logger.error(f"Testing failed: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
