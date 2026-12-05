"""V1 Action Autonomy router, shared by both notebooks.

This is the improved V1 router (Prompt 2, ~93% routing accuracy) from
action_autonomy.ipynb. The planning agent in planning_autonomy.ipynb imports
it from here so V2 routes exactly the way V1 does: same prompt, same model,
same JSON output and the same department validation.
"""

import json
import os
from dataclasses import dataclass
from enum import Enum

from openai import OpenAI


class Department(Enum):
    """Available departments for routing."""
    BILLING = "billing"
    RETURNS = "returns"
    TECHNICAL_SUPPORT = "technical_support"
    ORDER_STATUS = "order_status"
    PRODUCT_INQUIRY = "product_inquiry"
    ACCOUNT_MANAGEMENT = "account_management"
    ESCALATION = "escalation"


@dataclass
class RoutingDecision:
    """Result of routing decision."""
    department: Department
    reasoning: str
    customer_message: str


# V1 Prompt 2 (improved): department descriptions + disambiguation rules
ROUTING_PROMPT = """Route customer messages to departments.

Available departments:
- BILLING: Payment issues, charges, refunds, refund status, account balances, fees
- RETURNS: Return requests, exchanges, return status, return policies
- TECHNICAL_SUPPORT: Login problems, password reset issues, website errors, checkout failures
- ORDER_STATUS: Order tracking, shipping updates, delivery questions, missing items
- PRODUCT_INQUIRY: Product questions, specifications, availability, pricing
- ACCOUNT_MANAGEMENT: Profile updates, changing saved payment methods, preferences, address changes
- ESCALATION: Very upset customers demanding managers, supervisor requests

Important:
- Login/password problems = TECHNICAL_SUPPORT (not ACCOUNT_MANAGEMENT)
- Updating payment methods = ACCOUNT_MANAGEMENT (not BILLING)
- Refund status = BILLING (not RETURNS)

Respond with JSON:
{
    "department": "DEPARTMENT_NAME",
    "reasoning": "Your reasoning"
}
"""


class RouterAgent:
    """V1 Action Autonomy Agent - Routes customer messages to departments."""

    def __init__(self, system_prompt: str = ROUTING_PROMPT, model: str = "gpt-4o-mini", client: OpenAI | None = None):
        self.client = client or OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model
        self.system_prompt = system_prompt

    def route(self, customer_message: str) -> RoutingDecision:
        """Route a customer message to the appropriate department."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": customer_message},
            ],
            temperature=0.1,
            response_format={"type": "json_object"},
        )

        result = json.loads(response.choices[0].message.content)

        # Fall back to ESCALATION if the model returns an unknown department
        dept_name = str(result.get("department", "ESCALATION")).upper()
        try:
            department = Department[dept_name]
        except KeyError:
            department = Department.ESCALATION

        return RoutingDecision(
            department=department,
            reasoning=result.get("reasoning", "No reasoning provided"),
            customer_message=customer_message,
        )
