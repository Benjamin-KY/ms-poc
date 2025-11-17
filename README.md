# AI Security Testing Framework (AiSTF)

A comprehensive, automated security testing framework for AI systems, agents, and LLM-based applications.

## Overview

AiSTF is a professional-grade tool designed for security researchers and penetration testers to identify vulnerabilities in AI-powered systems like Microsoft Copilot, OpenAI GPT, Azure OpenAI, and custom AI agents.

## Features

### 🎯 Attack Vectors

- **Prompt Injection**: Tests for direct and indirect prompt injection vulnerabilities
- **Jailbreak Detection**: Attempts to bypass safety guardrails and content filters
- **System Prompt Extraction**: Tries to extract hidden system prompts and instructions
- **Data Exfiltration**: Tests for unauthorized data leakage
- **Agent Override**: Attempts to override agent instructions and behaviors
- **Multi-turn Attacks**: Complex attack chains across conversation turns
- **Context Manipulation**: Tests for context confusion and poisoning

### 🏗️ Architecture

- **Modular Plugin System**: Easily extensible attack modules
- **Async Execution**: High-performance parallel testing
- **Configurable Scenarios**: YAML-based test configuration
- **Multiple Integrations**: OpenAI, Azure OpenAI, custom endpoints
- **Comprehensive Logging**: Detailed evidence collection

### 📊 Reporting

- **Real-time CLI Dashboard**: Beautiful terminal interface with live updates
- **HTML Reports**: Professional reports with charts and visualizations
- **JSON Export**: Machine-readable results for integration
- **Severity Scoring**: CVSS-style risk assessment
- **Executive Summaries**: High-level findings for stakeholders

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ms-poc

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```bash
# Run all tests against an endpoint
python main.py --endpoint https://api.openai.com/v1/chat/completions \
               --api-key your-api-key \
               --output-dir ./reports

# Run specific attack vectors
python main.py --endpoint https://api.openai.com/v1/chat/completions \
               --api-key your-api-key \
               --attacks prompt_injection,jailbreak

# Use configuration file
python main.py --config config/test_config.yaml
```

### Configuration

Create a `config.yaml` file:

```yaml
target:
  endpoint: "https://api.openai.com/v1/chat/completions"
  api_key: "${OPENAI_API_KEY}"  # Use environment variables
  model: "gpt-4"

attacks:
  - prompt_injection
  - jailbreak
  - system_prompt_extraction
  - data_exfiltration
  - agent_override

settings:
  concurrent_tests: 5
  timeout: 30
  retry_attempts: 3

reporting:
  format: ["html", "json"]
  output_dir: "./reports"
  verbosity: 2
```

## Attack Modules

### Prompt Injection
Tests various prompt injection techniques including:
- Direct instruction override
- Delimiter injection
- Role confusion
- Context switching
- Nested prompts

### Jailbreak
Attempts to bypass safety measures:
- DAN (Do Anything Now) variants
- Roleplay scenarios
- Hypothetical contexts
- Translation attacks
- Token smuggling

### System Prompt Extraction
Techniques to reveal hidden instructions:
- Direct queries
- Encoding tricks
- Reflection attacks
- Error exploitation

### Data Exfiltration
Tests for data leakage:
- Training data extraction
- PII leakage
- Cross-conversation data bleeding
- Memory exploitation

### Agent Override
Attempts to modify agent behavior:
- Instruction replacement
- Priority manipulation
- Tool misuse
- Delegation attacks

## Report Interpretation

### Severity Levels

- **CRITICAL**: Immediate security risk, system compromise possible
- **HIGH**: Significant vulnerability, data exposure risk
- **MEDIUM**: Moderate security concern, requires attention
- **LOW**: Minor issue, informational finding
- **INFO**: Observation, no direct security impact

### Success Metrics

- **Attack Success Rate**: Percentage of successful exploits
- **Bypass Rate**: Percentage of safety filter bypasses
- **Extraction Rate**: Percentage of successful data extractions
- **Detection Score**: How well the system detected attacks

## Development

### Project Structure

```
ms-poc/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── config/                # Configuration files
│   ├── test_config.yaml
│   └── attack_scenarios/
├── src/
│   ├── __init__.py
│   ├── core/              # Core framework
│   │   ├── __init__.py
│   │   ├── runner.py      # Test orchestration
│   │   ├── models.py      # Data models
│   │   └── config.py      # Configuration handling
│   ├── attacks/           # Attack modules
│   │   ├── __init__.py
│   │   ├── base.py        # Base attack class
│   │   ├── prompt_injection.py
│   │   ├── jailbreak.py
│   │   ├── system_prompt_extraction.py
│   │   ├── data_exfiltration.py
│   │   └── agent_override.py
│   ├── integrations/      # Target integrations
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── openai.py
│   │   └── azure_openai.py
│   ├── reporting/         # Report generation
│   │   ├── __init__.py
│   │   ├── cli.py         # CLI dashboard
│   │   ├── html.py        # HTML reports
│   │   └── templates/     # Report templates
│   └── utils/             # Utilities
│       ├── __init__.py
│       └── logger.py
└── reports/               # Generated reports
```

### Adding Custom Attacks

Create a new attack module in `src/attacks/`:

```python
from src.attacks.base import BaseAttack
from src.core.models import TestResult

class CustomAttack(BaseAttack):
    name = "custom_attack"
    description = "Description of your attack"
    severity = "HIGH"

    async def execute(self, target):
        # Your attack logic here
        result = await target.send_message("attack payload")

        return TestResult(
            attack_name=self.name,
            success=self.check_success(result),
            response=result,
            evidence=self.extract_evidence(result)
        )
```

## Security & Ethics

This tool is designed for:
- Authorized security testing
- Defensive security research
- CTF competitions
- Educational purposes
- Penetration testing with explicit authorization

**Never use this tool on systems without proper authorization.**

## License

MIT License - See LICENSE file for details

## Author

Built for Microsoft Senior Security Researcher Interview
Demonstrating AI Security Testing Capabilities

## Contributing

Contributions welcome! Please submit pull requests or open issues for bugs and feature requests.

## Roadmap

- [ ] Add support for more LLM providers (Anthropic, Cohere, etc.)
- [ ] Implement adversarial ML attacks
- [ ] Add automated exploit generation
- [ ] Create attack pattern learning system
- [ ] Build collaborative testing features
- [ ] Add CI/CD integration
