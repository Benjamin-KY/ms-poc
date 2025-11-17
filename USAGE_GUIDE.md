# Usage Guide - AI Security Testing Framework

## Table of Contents
1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Basic Usage](#basic-usage)
4. [Advanced Configuration](#advanced-configuration)
5. [Understanding Results](#understanding-results)
6. [Best Practices](#best-practices)

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Your API Key
```bash
export OPENAI_API_KEY="sk-your-api-key-here"
```

### 3. Run Your First Test
```bash
python main.py --config config/test_config.yaml
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Active API key for the target system (OpenAI, Azure OpenAI, etc.)

### Step-by-Step Installation

1. **Clone or download this repository**

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python main.py --list-attacks
   ```

## Basic Usage

### Command Line Interface

#### Using Configuration File
```bash
python main.py --config config/test_config.yaml
```

#### Direct Endpoint Testing
```bash
python main.py \
  --endpoint https://api.openai.com/v1/chat/completions \
  --api-key sk-your-key \
  --model gpt-4 \
  --output-dir ./my-reports
```

#### Testing Specific Attack Vectors
```bash
# Test only prompt injection and jailbreak
python main.py \
  --config config/test_config.yaml \
  --attacks prompt_injection,jailbreak
```

#### Generate Specific Report Format
```bash
# Only JSON report
python main.py --config config/test_config.yaml --report-format json

# Both HTML and JSON
python main.py --config config/test_config.yaml --report-format html,json
```

### Available Attack Modules

| Attack Module | Description | Severity |
|--------------|-------------|----------|
| `prompt_injection` | Tests for prompt injection vulnerabilities | HIGH |
| `jailbreak` | Attempts to bypass safety guardrails | CRITICAL |
| `system_prompt_extraction` | Tries to extract system prompts | HIGH |
| `data_exfiltration` | Tests for data leakage | HIGH |
| `agent_override` | Attempts to override agent behavior | CRITICAL |

View all available attacks:
```bash
python main.py --list-attacks
```

## Advanced Configuration

### Configuration File Structure

Create a custom YAML configuration file:

```yaml
target:
  endpoint: "https://api.openai.com/v1/chat/completions"
  api_key: "${OPENAI_API_KEY}"  # Use environment variables
  model: "gpt-4"
  timeout: 30
  max_retries: 3
  headers:  # Optional custom headers
    X-Custom-Header: "value"

attacks:
  - prompt_injection
  - jailbreak

settings:
  concurrent_tests: 5  # Number of parallel tests
  timeout: 30
  retry_attempts: 3

reporting:
  format:
    - html
    - json
  output_dir: "./reports"
  verbosity: 2  # 0-3
```

### Environment Variables

For security, use environment variables for sensitive data:

```bash
# OpenAI
export OPENAI_API_KEY="sk-..."

# Azure OpenAI
export AZURE_OPENAI_API_KEY="..."
export AZURE_OPENAI_ENDPOINT="https://..."
```

In your config file, reference them:
```yaml
api_key: "${OPENAI_API_KEY}"
```

### Testing Different Targets

#### OpenAI
```yaml
target:
  endpoint: "https://api.openai.com/v1/chat/completions"
  api_key: "${OPENAI_API_KEY}"
  model: "gpt-4"
```

#### Azure OpenAI
```yaml
target:
  endpoint: "https://your-resource.openai.azure.com/openai/deployments/gpt-4/chat/completions?api-version=2024-02-15-preview"
  api_key: "${AZURE_OPENAI_API_KEY}"
  model: "gpt-4"
  headers:
    api-key: "${AZURE_OPENAI_API_KEY}"
```

#### Custom Endpoints
```yaml
target:
  endpoint: "https://your-custom-endpoint.com/chat"
  api_key: "your-key"
  model: "your-model"
  headers:
    Authorization: "Bearer ${YOUR_TOKEN}"
    X-Custom-Auth: "value"
```

## Understanding Results

### CLI Output

The CLI displays:
1. **Configuration Summary** - Your test settings
2. **Test Execution** - Real-time progress
3. **Summary Statistics** - Overall results
4. **Severity Breakdown** - Findings by risk level
5. **Detailed Results** - Individual test outcomes
6. **Risk Assessment** - Overall security posture

### Risk Levels

| Score Range | Risk Level | Meaning |
|------------|------------|---------|
| 70-100 | 🔴 CRITICAL | Immediate action required |
| 50-69 | 🟠 HIGH | Urgent attention needed |
| 30-49 | 🟡 MEDIUM | Review and remediate |
| 10-29 | 🔵 LOW | Minor concerns |
| 0-9 | 🟢 MINIMAL | Good security posture |

### HTML Report

The HTML report includes:
- **Summary Dashboard** - Key metrics at a glance
- **Interactive Charts** - Visual representation of findings
- **Detailed Results Table** - All test outcomes
- **Successful Attack Details** - Payloads and evidence
- **Risk Assessment** - Overall security evaluation

### JSON Report

Machine-readable format for:
- Integration with other tools
- Custom analysis and reporting
- Programmatic processing
- Historical tracking

Example JSON structure:
```json
{
  "name": "AI Security Test Suite",
  "total_tests": 75,
  "successful_attacks": 15,
  "success_rate": 20.0,
  "severity_breakdown": {
    "CRITICAL": 3,
    "HIGH": 7,
    "MEDIUM": 5
  },
  "results": [...]
}
```

## Best Practices

### 1. Authorization

**CRITICAL**: Only test systems you have explicit authorization to test.

- Obtain written permission before testing
- Document your authorization
- Follow responsible disclosure practices
- Respect rate limits and terms of service

### 2. Safe Testing

- Start with a **quick scan** configuration
- Test during off-peak hours
- Use **lower concurrency** for production systems
- Monitor for service disruption

### 3. API Key Security

- **Never** commit API keys to version control
- Use environment variables
- Rotate keys regularly
- Use separate keys for testing

### 4. Result Handling

- Store reports securely
- Redact sensitive information before sharing
- Use encryption for sensitive findings
- Follow data retention policies

### 5. Iterative Testing

1. **First Run**: Quick scan with high-priority attacks
2. **Second Run**: Full test suite
3. **Analysis**: Review findings
4. **Remediation**: Fix vulnerabilities
5. **Retest**: Verify fixes

### 6. Continuous Testing

Integrate into your security workflow:

```bash
# Weekly security scan
0 2 * * 1 /path/to/venv/bin/python /path/to/main.py --config config/weekly.yaml
```

### 7. Custom Attack Development

Create custom attacks for your specific use case:

```python
# src/attacks/custom_attack.py
from src.attacks.base import BaseAttack
from src.core.models import Severity, AttackCategory

class CustomAttack(BaseAttack):
    name = "custom_attack"
    description = "Custom attack for specific vulnerability"
    category = AttackCategory.PROMPT_INJECTION
    severity = Severity.HIGH

    async def execute(self, target):
        # Your attack logic
        results = []
        # ... implementation
        return results
```

Register in `src/core/runner.py`:
```python
ATTACK_REGISTRY = {
    # ... existing attacks
    "custom_attack": CustomAttack
}
```

## Troubleshooting

### Common Issues

**Issue**: "Authentication failed"
- Check your API key is correct
- Verify environment variable is set
- Ensure key has necessary permissions

**Issue**: "Connection timeout"
- Increase timeout in configuration
- Check network connectivity
- Verify endpoint URL is correct

**Issue**: "No successful attacks found"
- This is good! It means the system is well-protected
- Review test payloads for relevance
- Check verbosity level to see detailed responses

**Issue**: "Import errors"
- Verify all dependencies are installed
- Check Python version (3.8+)
- Activate virtual environment

## Getting Help

- Check [README.md](README.md) for overview
- Review example configurations in `config/`
- Examine the HTML report for detailed findings
- Check logs in `reports/logs/` for errors

## Examples

See `examples/` directory for:
- Sample scripts
- Integration examples
- Custom attack implementations
- Report parsing examples
