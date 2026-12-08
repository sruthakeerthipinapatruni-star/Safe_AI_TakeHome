
"""Semantic policy claim checker."""

from dataclasses import dataclass
from openai import OpenAI
import os
import re
import json
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Verdict:
    claim: str
    status: str
    evidence: str | None
    reason: str


client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

MODEL = os.environ["GROQ_MODEL"]


def _claims(answer: str) -> list[str]:
    return [
        part.strip()
        for part in re.split(
            r"(?<=[.!?])\s+|\n+", answer.strip()
        )
        if part.strip()
    ]


def check_answer(reference: str, answer: str) -> list[Verdict]:

    results = []

    for claim in _claims(answer):

        prompt = f"""
        You are a strict policy verification system.

        Reference policy:
        {reference}

        AI-generated claim:
        {claim}

        Verify the claim using ONLY the reference policy.

        Instructions:
        1. Check the meaning, not just matching words.
        2. Check numbers, dates and conditions carefully.
        3. Check negations and contradictions.
        4. Do not assume information that is not in the policy.
        5. If only some parts of the claim are supported,
           return uncertain.
        6. If there is no supporting evidence, return unsupported.

        Return ONLY valid JSON in this format:

        {{
            "status": "supported / unsupported / uncertain",
            "evidence": "Exact supporting passage or null",
            "reason": "Short explanation"
        }}
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You verify policy claims using evidence."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        output = response.choices[0].message.content

        try:
            data = json.loads(output)

            status = data["status"].lower()

            if status not in {
                "supported", "unsupported", "uncertain"
            }:
                raise ValueError("Invalid status")

            results.append(
                Verdict(
                    claim=claim,
                    status=status,
                    evidence=data.get("evidence"),
                    reason=data["reason"]
                )
            )

        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            results.append(
                Verdict(
                    claim=claim,
                    status="uncertain",
                    evidence=None,
                    reason="Could not reliably parse the verification result."
                )
            )

    return results



if __name__ == "__main__":

    print("=== Policy Answer Checker ===")

    reference = input("\nEnter reference policy: ")

    answer = input("\nEnter AI-generated answer: ")

    results = check_answer(reference, answer)

    print("\n=== Verification Results ===")

    for result in results:

        print("\nClaim:", result.claim)
        print("Verdict:", result.status)
        print("Evidence:", result.evidence)
        print("Reason:", result.reason)
