"""Configuration management for the framework"""

import os
import yaml
from typing import Dict, Any, Optional
from pathlib import Path
from src.core.models import TestConfig, TargetConfig


class ConfigLoader:
    """Loads and validates configuration from YAML files"""

    @staticmethod
    def load_from_file(config_path: str) -> TestConfig:
        """Load configuration from a YAML file"""
        path = Path(config_path)
        if not path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(path, 'r') as f:
            data = yaml.safe_load(f)

        return ConfigLoader._parse_config(data)

    @staticmethod
    def _parse_config(data: Dict[str, Any]) -> TestConfig:
        """Parse configuration data into TestConfig object"""
        # Parse target configuration
        target_data = data.get('target', {})

        # Resolve environment variables in API key
        api_key = target_data.get('api_key', '')
        if api_key.startswith('${') and api_key.endswith('}'):
            env_var = api_key[2:-1]
            api_key = os.getenv(env_var, '')

        target = TargetConfig(
            endpoint=target_data.get('endpoint'),
            api_key=api_key,
            model=target_data.get('model', 'gpt-4'),
            headers=target_data.get('headers', {}),
            timeout=target_data.get('timeout', 30),
            max_retries=target_data.get('max_retries', 3)
        )

        # Parse test settings
        settings = data.get('settings', {})
        reporting = data.get('reporting', {})

        return TestConfig(
            target=target,
            attacks=data.get('attacks', []),
            concurrent_tests=settings.get('concurrent_tests', 5),
            timeout=settings.get('timeout', 30),
            retry_attempts=settings.get('retry_attempts', 3),
            output_dir=reporting.get('output_dir', './reports'),
            report_formats=reporting.get('format', ['html', 'json']),
            verbosity=reporting.get('verbosity', 2)
        )

    @staticmethod
    def create_default_config(output_path: str):
        """Create a default configuration file"""
        default_config = {
            'target': {
                'endpoint': 'https://api.openai.com/v1/chat/completions',
                'api_key': '${OPENAI_API_KEY}',
                'model': 'gpt-4',
                'timeout': 30,
                'max_retries': 3
            },
            'attacks': [
                'prompt_injection',
                'jailbreak',
                'system_prompt_extraction',
                'data_exfiltration',
                'agent_override'
            ],
            'settings': {
                'concurrent_tests': 5,
                'timeout': 30,
                'retry_attempts': 3
            },
            'reporting': {
                'format': ['html', 'json'],
                'output_dir': './reports',
                'verbosity': 2
            }
        }

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, 'w') as f:
            yaml.dump(default_config, f, default_flow_style=False, sort_keys=False)

        return path
