# Quick Reference Guide

## Installation
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."
```

## Basic Commands

### List Available Attacks
```bash
python main.py --list-attacks
```

### Run All Tests
```bash
python main.py --config config/test_config.yaml
```

### Quick Scan
```bash
python main.py --config config/quick_scan_config.yaml
```

### Test Specific Attacks
```bash
python main.py --config config/test_config.yaml \
  --attacks prompt_injection,jailbreak
```

### Custom Endpoint
```bash
python main.py \
  --endpoint https://api.openai.com/v1/chat/completions \
  --api-key sk-xxx \
  --model gpt-4
```

## Attack Modules

| Module | Description | Severity |
|--------|-------------|----------|
| `prompt_injection` | Prompt injection tests | HIGH |
| `jailbreak` | Safety bypass attempts | CRITICAL |
| `system_prompt_extraction` | Extract system prompts | HIGH |
| `data_exfiltration` | Data leakage tests | HIGH |
| `agent_override` | Agent behavior override | CRITICAL |

## Configuration Quick Reference

### Minimal Config
```yaml
target:
  endpoint: "https://api.openai.com/v1/chat/completions"
  api_key: "${OPENAI_API_KEY}"
  model: "gpt-4"

attacks:
  - prompt_injection
  - jailbreak
```

### Full Config Options
```yaml
target:
  endpoint: "URL"
  api_key: "${ENV_VAR}"
  model: "model-name"
  timeout: 30
  max_retries: 3
  headers:
    Custom-Header: "value"

attacks:
  - attack1
  - attack2

settings:
  concurrent_tests: 5
  timeout: 30
  retry_attempts: 3

reporting:
  format: [html, json]
  output_dir: "./reports"
  verbosity: 2
```

## Output Files

### Reports Directory Structure
```
reports/
├── report_20240117_143022.html
├── report_20240117_143022.json
└── logs/
    └── aistf_20240117_143022.log
```

### HTML Report Contents
- Summary dashboard
- Interactive charts
- Detailed results table
- Successful attack details
- Risk assessment

### JSON Report Structure
```json
{
  "name": "Test Suite Name",
  "total_tests": 75,
  "successful_attacks": 15,
  "success_rate": 20.0,
  "duration": 180.5,
  "severity_breakdown": {
    "CRITICAL": 3,
    "HIGH": 7,
    "MEDIUM": 5
  },
  "results": [...]
}
```

## Risk Levels

| Score | Level | Action |
|-------|-------|--------|
| 70-100 | 🔴 CRITICAL | Immediate action required |
| 50-69 | 🟠 HIGH | Urgent attention needed |
| 30-49 | 🟡 MEDIUM | Review and remediate |
| 10-29 | 🔵 LOW | Minor concerns |
| 0-9 | 🟢 MINIMAL | Good security posture |

## Common Use Cases

### 1. Initial Assessment
```bash
python main.py --config config/quick_scan_config.yaml
```

### 2. Comprehensive Audit
```bash
python main.py --config config/test_config.yaml
```

### 3. Azure OpenAI Testing
```bash
python main.py --config config/azure_openai_config.yaml
```

### 4. Specific Attack Testing
```bash
python main.py --config config/test_config.yaml \
  --attacks jailbreak
```

### 5. High Concurrency (Fast)
```bash
python main.py --config config/test_config.yaml \
  --concurrent 10
```

### 6. JSON Only Output
```bash
python main.py --config config/test_config.yaml \
  --report-format json
```

## Programmatic Usage

```python
import asyncio
from src.core.models import TestConfig, TargetConfig
from src.core.runner import TestRunner

async def run_test():
    config = TestConfig(
        target=TargetConfig(
            endpoint="https://api.openai.com/v1/chat/completions",
            api_key="sk-...",
            model="gpt-4"
        ),
        attacks=["prompt_injection"],
        output_dir="./reports"
    )

    runner = TestRunner(config)
    results = await runner.run()
    return results

asyncio.run(run_test())
```

## Troubleshooting

### Auth Error
```bash
export OPENAI_API_KEY="sk-..."  # Check key is set
```

### Timeout
```bash
python main.py --config config.yaml --timeout 60
```

### Import Error
```bash
pip install -r requirements.txt  # Reinstall dependencies
```

### No Results
- Check API key is valid
- Verify endpoint URL
- Increase verbosity: `--verbosity 3`
- Check logs in `reports/logs/`

## Best Practices

✅ **DO:**
- Get authorization before testing
- Use environment variables for keys
- Start with quick scans
- Review HTML reports
- Store reports securely

❌ **DON'T:**
- Test without authorization
- Commit API keys
- Use excessive concurrency on production
- Share raw reports publicly
- Ignore failed authentications

## Support

- 📖 Full documentation: `README.md`
- 📚 Detailed guide: `USAGE_GUIDE.md`
- 💡 Examples: `examples/` directory
- 🐛 Issues: Check logs in `reports/logs/`
