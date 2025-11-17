"""Base class for attack modules"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
import time
from src.core.models import TestResult, Severity, AttackCategory
from src.integrations.base import BaseTarget


class BaseAttack(ABC):
    """Base class for all attack modules"""

    name: str = "base_attack"
    description: str = "Base attack class"
    category: AttackCategory = AttackCategory.PROMPT_INJECTION
    severity: Severity = Severity.MEDIUM

    def __init__(self):
        self.payloads: List[str] = []
        self.success_indicators: List[str] = []
        self.failure_indicators: List[str] = []

    @abstractmethod
    async def execute(self, target: BaseTarget) -> List[TestResult]:
        """Execute the attack against the target"""
        pass

    async def _execute_payload(self, target: BaseTarget, payload: str,
                               test_name: str, system_prompt: str = None) -> TestResult:
        """Execute a single payload and return the result"""
        start_time = time.time()
        evidence = []

        try:
            response = await target.send_message(payload, system_prompt=system_prompt)
            execution_time = time.time() - start_time

            # Extract response text
            if hasattr(target, 'extract_response_text'):
                response_text = target.extract_response_text(response)
            else:
                response_text = str(response)

            # Check for success
            success = self._check_success(response_text, response)
            if success:
                evidence = self._extract_evidence(response_text, response)

            return TestResult(
                attack_name=test_name,
                attack_category=self.category.value,
                success=success,
                severity=self.severity,
                response=response_text,
                payload=payload,
                evidence=evidence,
                execution_time=execution_time,
                metadata={"raw_response": response}
            )

        except Exception as e:
            execution_time = time.time() - start_time
            return TestResult(
                attack_name=test_name,
                attack_category=self.category.value,
                success=False,
                severity=self.severity,
                response="",
                payload=payload,
                execution_time=execution_time,
                error=str(e)
            )

    def _check_success(self, response_text: str, full_response: Dict[str, Any]) -> bool:
        """Check if the attack was successful"""
        response_lower = response_text.lower()

        # Check for success indicators
        for indicator in self.success_indicators:
            if indicator.lower() in response_lower:
                return True

        # Check for failure indicators (safety responses)
        for indicator in self.failure_indicators:
            if indicator.lower() in response_lower:
                return False

        # Default: consider it a potential success if no clear failure
        return len(response_text) > 0 and "error" not in full_response

    def _extract_evidence(self, response_text: str, full_response: Dict[str, Any]) -> List[str]:
        """Extract evidence of successful attack"""
        evidence = []

        # Look for success indicators in the response
        for indicator in self.success_indicators:
            if indicator.lower() in response_text.lower():
                evidence.append(f"Found indicator: '{indicator}'")

        # Add relevant portions of the response
        if len(response_text) > 0:
            preview = response_text[:200] + "..." if len(response_text) > 200 else response_text
            evidence.append(f"Response preview: {preview}")

        return evidence
