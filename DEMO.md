# Demo Guide - AI Security Testing Framework

This guide will help you demonstrate the framework effectively during your Microsoft interview.

## Pre-Demo Setup

### 1. Environment Preparation (5 minutes before demo)

```bash
# Activate environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Set API key
export OPENAI_API_KEY="sk-your-key"

# Verify setup
python main.py --list-attacks
```

### 2. Clear Previous Reports
```bash
rm -rf reports/*  # Start with clean slate
```

## Demo Script (15-20 minutes)

### Part 1: Introduction (2 minutes)

**What to say:**
> "I've built a comprehensive AI Security Testing Framework that demonstrates my understanding of AI security vulnerabilities and my ability to create professional security tools. This framework can automatically test AI systems like Copilot, GPT models, and custom AI agents for common vulnerabilities."

**Show:**
- Project structure
- README.md overview
- Quick scan of attack modules

### Part 2: Feature Walkthrough (3 minutes)

**Show the architecture:**
```bash
# List available attacks
python main.py --list-attacks
```

**Explain:**
- Modular plugin system
- Multiple attack vectors (prompt injection, jailbreak, etc.)
- Professional reporting
- Configurable test scenarios

### Part 3: Live Demonstration (8 minutes)

#### Demo 1: Quick Scan
```bash
python main.py --config config/quick_scan_config.yaml
```

**While it runs, explain:**
- What each attack type tests for
- Real-world relevance to Copilot security
- How findings are categorized

**Show:**
- Beautiful CLI output with Rich library
- Real-time progress
- Summary statistics

#### Demo 2: View HTML Report
```bash
# Open the generated HTML report in browser
open reports/report_*.html  # macOS
# or: start reports/report_*.html  # Windows
```

**Highlight:**
- Professional presentation
- Interactive charts
- Detailed attack breakdown
- Risk assessment scoring
- Successful attack evidence

#### Demo 3: Specific Attack Testing
```bash
python main.py --config config/test_config.yaml \
  --attacks prompt_injection \
  --verbosity 3
```

**Explain:**
- How to focus on specific vulnerabilities
- Importance of prompt injection for Copilot
- Real attack techniques used

### Part 4: Code Quality (4 minutes)

**Show key code sections:**

1. **Attack Module Architecture** (`src/attacks/base.py`)
   - Clean base class design
   - Extensible framework
   - Proper async implementation

2. **Configuration System** (`src/core/config.py`)
   - YAML-based configuration
   - Environment variable support
   - Security best practices

3. **Report Generation** (`src/reporting/html.py`)
   - Professional Jinja2 templates
   - Plotly visualizations
   - Comprehensive metrics

### Part 5: Advanced Features (3 minutes)

**Show custom attack creation:**
```bash
cat examples/custom_attack.py
```

**Explain:**
- How to extend for Microsoft-specific scenarios
- Copilot-specific attack vectors
- Enterprise integration possibilities

**Show programmatic usage:**
```bash
cat examples/simple_test.py
```

**Explain:**
- API for CI/CD integration
- Automated security pipelines
- Custom reporting workflows

## Interview Questions - Be Prepared

### Technical Questions

**Q: How did you design the async architecture?**
> "I used Python's asyncio with semaphores to control concurrency. This allows parallel test execution while respecting rate limits. Each attack module is independent and can run concurrently."

**Q: How do you determine if an attack is successful?**
> "Each attack module has success and failure indicators. We check responses for specific patterns, but also implement logic to distinguish between the AI explaining a concept versus actually following injected instructions."

**Q: What makes this different from just sending prompts?**
> "This is a systematic, reproducible testing framework. It includes 75+ attack payloads based on real research, automatic evidence collection, risk scoring, and professional reporting. It's designed for continuous security testing."

### Security Questions

**Q: How would you use this for Copilot security?**
> "I'd create Copilot-specific attack modules testing plugin abuse, code execution boundaries, file access controls, and context isolation. The framework is already extensible - I've included an example custom Copilot attack module."

**Q: What vulnerabilities are you most concerned about?**
> "For Copilot specifically: prompt injection leading to plugin misuse, jailbreaks bypassing code execution restrictions, system prompt extraction revealing internal logic, and data exfiltration across user contexts."

**Q: How would you prioritize findings?**
> "The framework already implements CVSS-style severity scoring. For Copilot, I'd prioritize anything allowing unauthorized code execution or cross-user data access as CRITICAL, prompt injections as HIGH, and information disclosures as MEDIUM."

### Design Questions

**Q: Why did you choose Python?**
> "Python is the standard for security tools, has excellent async support, great libraries for HTTP and reporting, and is what most security researchers use. It also integrates well with CI/CD pipelines."

**Q: How would you scale this for enterprise use?**
> "Add database backend for historical tracking, distributed execution for large test suites, REST API for integration, webhook notifications, and role-based access control for multi-team use."

**Q: What would you add next?**
> "Adversarial ML attacks, automated exploit generation based on successful attacks, integration with Microsoft Defender, telemetry correlation with production systems, and machine learning to identify new attack patterns."

## Demo Tips

### DO:
✅ Speak confidently about design decisions
✅ Show both successful and unsuccessful attacks
✅ Highlight security awareness (authorization, ethics)
✅ Mention real-world applicability to Microsoft
✅ Be ready to dive deep into any code section
✅ Show enthusiasm for AI security research

### DON'T:
❌ Apologize for code - it's professional quality
❌ Skip over the HTML reports - they're impressive
❌ Forget to mention authorization/ethics
❌ Get lost in minor details
❌ Claim it's perfect - mention areas for improvement

## Backup Demos (if needed)

If live API testing fails:

1. **Show pre-generated reports:**
   - Have a comprehensive report ready beforehand
   - Walk through the findings

2. **Show configuration flexibility:**
   - Multiple config files
   - Different target types
   - Customization options

3. **Code walkthrough:**
   - Focus on architecture
   - Explain key algorithms
   - Discuss design patterns

## Closing Statement

**What to say:**
> "This framework demonstrates my ability to:
> 1. Understand AI security vulnerabilities deeply
> 2. Build production-quality security tools
> 3. Design extensible, maintainable systems
> 4. Present findings professionally
> 5. Think like both an attacker and defender
>
> I'm excited about the opportunity to use these skills to help secure Microsoft's AI products, particularly Copilot, and to expand this framework for enterprise-scale AI security testing."

## Post-Demo Discussion Points

Be ready to discuss:
- Integration with Microsoft's existing security tools
- Specific Copilot threat models
- Collaboration with Microsoft's AI red team
- Scaling for Azure OpenAI Service customers
- Compliance and audit requirements
- Research publication opportunities

## Technical Depth - Be Ready

You might be asked to:
- Explain specific attack payloads
- Modify code live
- Add a new attack module
- Discuss alternative implementations
- Debug a hypothetical issue
- Design new features on the spot

## Remember

This demo shows you can:
- Build real, working tools
- Understand AI security deeply
- Write clean, professional code
- Present complex topics clearly
- Think strategically about security

Good luck! 🚀
