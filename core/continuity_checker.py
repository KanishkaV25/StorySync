
import json
import os

import google.generativeai as genai
from dotenv import load_dotenv

from core.vectorstore import search_memory

# =========================
# LOAD GEMINI
# =========================

load_dotenv()

genai.configure(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# =========================
# CHECK CONTINUITY
# =========================

def check_continuity(
    scene_text,
    top_k=5
):

    # =====================
    # RETRIEVE MEMORY
    # =====================

    relevant_facts = search_memory(
        scene_text,
        top_k=top_k
    )

    facts_text = "\n".join(
        [
            f"- {fact}"
            for fact in relevant_facts
        ]
    )

    # =====================
    # BUILD PROMPT
    # =====================

    prompt = f"""
You are StorySync.

An expert story continuity editor and writing assistant.

Known Story Facts:

{facts_text}

New Scene:

{scene_text}

Your job:

1. Compare the new scene against known story facts.
2. Detect continuity contradictions.
3. Detect character inconsistencies.
4. Detect appearance inconsistencies.
5. Detect location inconsistencies.
6. Explain your reasoning.
7. Suggest ways to fix the issue.
8. If an issue exists, provide a rewritten version
   of the scene that preserves the author's intent
   while fixing the continuity problem.

IMPORTANT:

- Only flag issues supported by retrieved facts.
- If no contradiction exists, return "No Issue".
- Suggestions should help the writer revise the scene.
- Keep suggestions short and practical.
- Rewrite should be concise and natural.
- If no issue exists, rewrite should be an empty string.

Return ONLY valid JSON.

DO NOT use markdown.
DO NOT use code fences.
DO NOT return explanations outside JSON.

Schema:

{{
    "verdict": "",
    "confidence": "",
    "reason": "",
    "suggestions": [
        ""
    ],
    "rewrite": ""
}}

Possible verdict values:

- No Issue
- Potential Continuity Issue
- Major Continuity Issue

Possible confidence values:

- Low
- Medium
- High

If there is no issue:

{{
    "verdict": "No Issue",
    "confidence": "High",
    "reason": "...",
    "suggestions": [],
    "rewrite": ""
}}
"""

    # =====================
    # GEMINI CALL
    # =====================

    try:

        response = model.generate_content(
            prompt
        )

        raw = response.text.strip()

        raw = raw.replace(
            "```json",
            ""
        )

        raw = raw.replace(
            "```",
            ""
        )

        raw = raw.strip()

        try:

            analysis = json.loads(
                raw
            )

            # Ensure fields exist

            if "suggestions" not in analysis:
                analysis["suggestions"] = []

            if "rewrite" not in analysis:
                analysis["rewrite"] = ""

            return {
                "analysis": analysis,
                "relevant_facts": relevant_facts
            }

        except Exception:

            return {
                "analysis": {
                    "verdict": "Parsing Error",
                    "confidence": "Low",
                    "reason": raw,
                    "suggestions": [],
                    "rewrite": ""
                },
                "relevant_facts": relevant_facts
            }

    # =====================
    # API / QUOTA ERRORS
    # =====================

    except Exception as e:

        return {
            "analysis": {
                "verdict": "Gemini Unavailable",
                "confidence": "Low",
                "reason": str(e),
                "suggestions": [],
                "rewrite": ""
            },
            "relevant_facts": relevant_facts
        }

