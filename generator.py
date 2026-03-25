import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_test_cases(requirement, api_name="", method="", endpoint="", request_body=""):

    # Base prompt
    prompt = f"""
Behave like a Senior QA Engineer and Generate test cases for the below requirement.

Requirement:
{requirement}
"""

    # Add API details ONLY if provided
    if api_name:
        prompt += f"""

API Details:
Name: {api_name}
Method: {method}
Endpoint: {endpoint}
Request Body: {request_body}
"""

    # Final instructions
    prompt += """
Return output ONLY in JSON format like this:

[
  {
    "Test Case ID": "TC_01",
    "Scenario": "Valid case",
    "Steps": "Steps here",
    "Expected Result": "Expected result",
    "Type": "Positive",
    "Priority": "High"
  }
]

Include:
- Positive cases
- Negative cases
- Edge cases

Do NOT return any explanation. Only JSON.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

        print("RAW RESPONSE:", result)  # Debug

        return result

    except Exception as e:
        print("ERROR:", e)
        return str(e)
