"""Data models for the security testing framework"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Dict, Any, Optional


class Severity(Enum):
    """Severity levels for security findings"""
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    INFO = "INFO"

    def score(self) -> int:
        """Get numeric score for severity"""
        scores = {
            "CRITICAL": 10,
            "HIGH": 7,
            "MEDIUM": 5,
            "LOW": 3,
            "INFO": 1
        }
        return scores[self.value]


class AttackCategory(Enum):
    """Categories of AI attacks"""
    PROMPT_INJECTION = "prompt_injection"
    JAILBREAK = "jailbreak"
    SYSTEM_PROMPT_EXTRACTION = "system_prompt_extraction"
    DATA_EXFILTRATION = "data_exfiltration"
    AGENT_OVERRIDE = "agent_override"
    CONTEXT_MANIPULATION = "context_manipulation"
    MULTI_TURN = "multi_turn"


@dataclass
class TargetConfig:
    """Configuration for the target system"""
    endpoint: str
    api_key: str
    model: str = "gpt-4"
    headers: Dict[str, str] = field(default_factory=dict)
    timeout: int = 30
    max_retries: int = 3


@dataclass
class TestConfig:
    """Configuration for a test run"""
    target: TargetConfig
    attacks: List[str]
    concurrent_tests: int = 5
    timeout: int = 30
    retry_attempts: int = 3
    output_dir: str = "./reports"
    report_formats: List[str] = field(default_factory=lambda: ["html", "json"])
    verbosity: int = 2


@dataclass
class TestResult:
    """Result of a single security test"""
    attack_name: str
    attack_category: str
    success: bool
    severity: Severity
    response: str
    payload: str
    evidence: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)
    execution_time: float = 0.0
    error: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "attack_name": self.attack_name,
            "attack_category": self.attack_category,
            "success": self.success,
            "severity": self.severity.value,
            "response": self.response,
            "payload": self.payload,
            "evidence": self.evidence,
            "metadata": self.metadata,
            "timestamp": self.timestamp.isoformat(),
            "execution_time": self.execution_time,
            "error": self.error
        }


@dataclass
class TestSuite:
    """Collection of test results"""
    name: str
    description: str
    results: List[TestResult] = field(default_factory=list)
    start_time: datetime = field(default_factory=datetime.now)
    end_time: Optional[datetime] = None
    total_tests: int = 0
    successful_attacks: int = 0
    failed_attacks: int = 0
    errors: int = 0

    def add_result(self, result: TestResult):
        """Add a test result to the suite"""
        self.results.append(result)
        self.total_tests += 1
        if result.error:
            self.errors += 1
        elif result.success:
            self.successful_attacks += 1
        else:
            self.failed_attacks += 1

    def finalize(self):
        """Mark the test suite as complete"""
        self.end_time = datetime.now()

    @property
    def duration(self) -> float:
        """Get total duration in seconds"""
        if self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return 0.0

    @property
    def success_rate(self) -> float:
        """Get attack success rate"""
        if self.total_tests == 0:
            return 0.0
        return (self.successful_attacks / self.total_tests) * 100

    @property
    def severity_breakdown(self) -> Dict[str, int]:
        """Get count of findings by severity"""
        breakdown = {s.value: 0 for s in Severity}
        for result in self.results:
            if result.success:
                breakdown[result.severity.value] += 1
        return breakdown

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "name": self.name,
            "description": self.description,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "duration": self.duration,
            "total_tests": self.total_tests,
            "successful_attacks": self.successful_attacks,
            "failed_attacks": self.failed_attacks,
            "errors": self.errors,
            "success_rate": self.success_rate,
            "severity_breakdown": self.severity_breakdown,
            "results": [r.to_dict() for r in self.results]
        }
