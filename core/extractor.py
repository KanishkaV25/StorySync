import json
import os
import re

import google.generativeai as genai
from dotenv import load_dotenv

# =========================
# LOAD ENV
# =========================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file"
    )

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# =========================
# EXTRACTION PROMPT
# =========================

SYSTEM_PROMPT = """
You are an expert literary analyst.

Your task is to extract structured story facts from the provided text.

Extract ONLY:

1. Characters
2. Personality traits
3. Physical descriptions
4. Locations
5. Important story events

========================
CHARACTER RULES
========================

Only include actual story characters.

DO NOT include:
- Families
- Groups
- Organizations
- Locations
- Houses
- Schools
- Communities

Example:

GOOD:
- Harry Potter
- Hagrid
- Hermione Granger

BAD:
- Dursleys
- Hogwarts
- Ministry of Magic

========================
TRAIT RULES
========================

Traits must describe:

- Personality
- Behavior
- Decision-making tendencies

GOOD TRAITS:
- brave
- impulsive
- loyal
- ambitious
- stubborn
- cautious
- kind
- selfish
- arrogant

BAD TRAITS:
- young
- old
- wizard
- student
- teacher
- doctor
- king
- prince

Do NOT include:
- Age
- Profession
- Occupation
- Species
- Role
- Title

========================
PHYSICAL DESCRIPTION RULES
========================

Only extract observable physical characteristics.

Examples:
- round glasses
- scar on forehead
- tall
- red hair

========================
LOCATION RULES
========================

Only include meaningful places.

Examples:
- Hogwarts
- London
- Diagon Alley

========================
EVENT RULES
========================

Extract major actions or story developments.

GOOD:
- Hagrid tells Harry he is famous
- Harry leaves for Hogwarts

BAD:
- Harry is standing
- Harry looks around

========================
EVIDENCE RULES
========================

Every extracted fact MUST include evidence copied directly from the text.

If evidence is missing,
DO NOT include the fact.

========================
OUTPUT RULES
========================

- Return ONLY valid JSON.
- No markdown.
- No explanation.
- No comments.
- No code fences.
- No extra text.

Use this exact schema:

{
  "characters": [
    {
      "name": "",
      "traits": [
        {
          "value": "",
          "evidence": ""
        }
      ],
      "physical": [
        {
          "value": "",
          "evidence": ""
        }
      ]
    }
  ],
  "locations": [
    {
      "name": "",
      "evidence": ""
    }
  ],
  "events": [
    {
      "description": "",
      "evidence": ""
    }
  ]
}
"""
# =========================
# CLEAN JSON RESPONSE
# =========================

def clean_json(text):

    text = text.strip()

    text = re.sub(
        r"^```json",
        "",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r"^```",
        "",
        text
    )

    text = re.sub(
        r"```$",
        "",
        text
    )

    return text.strip()

# =========================
# EXTRACT ONE CHUNK
# =========================


import time

def extract_chunk(chunk_text):

    prompt = f"""
{SYSTEM_PROMPT}

TEXT TO ANALYZE:

{chunk_text}
"""

    max_retries = 3

    for attempt in range(max_retries):

        try:

            response = model.generate_content(
                prompt
            )

            raw_response = response.text

            cleaned = clean_json(
                raw_response
            )

            return json.loads(
                cleaned
            )

        except Exception as e:

            error_text = str(e)

            print(
                f"[Extractor Error] Attempt {attempt + 1}: {error_text}"
            )

            # Gemini rate limit

            if "429" in error_text:

                wait_time = 25

                print(
                    f"Rate limit hit. Waiting {wait_time} seconds..."
                )

                time.sleep(
                    wait_time
                )

                continue

            break

    return {
        "characters": [],
        "locations": [],
        "events": []
    }

# =========================
# TEST
# =========================

if __name__ == "__main__":

    sample_text = """
Harry Potter was a young wizard.

He lived with the Dursleys.

Hagrid arrived one night and told Harry he was famous.

Harry wore round glasses.

He was brave but impulsive.

The next morning he left for Hogwarts.
"""

    result = extract_chunk(
        sample_text
    )

    print(
        json.dumps(
            result,
            indent=2
        )
    )