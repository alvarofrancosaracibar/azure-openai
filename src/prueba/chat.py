import json
from client import OpenAIClient
from schemas import validate_input, validate_output, OUTPUT_SCHEMA


def chat_completion(system_prompt: str, user_prompt: str) -> dict:
    """Runs a ChatCompletion with schema validation for input and output."""

    # Validate input fields
    validate_input({
        "system_prompt": system_prompt,
        "user_prompt": user_prompt
    })

    client = OpenAIClient()

    # Build schema instruction
    schema_instruction = (
        "You must reply STRICTLY using the following JSON structure:\n"
        f"{json.dumps(OUTPUT_SCHEMA['properties'], indent=2)}"
    )

    # Build prompt
    #prompt = f"<|system|>\n{system_prompt}\n{schema_instruction}\n<|user|>\n{user_prompt}"

    full_system_msg = f"{system_prompt}\n{schema_instruction}"
    
    messages_payload = [
        {"role": "system", "content": full_system_msg},
        {"role": "user", "content": user_prompt}
    ]

    # Call API with backoff handled internally
    response = client.call_responses(
        model="gpt-4.1",
        max_output=10000,
        temperature=0.2,
        messages=messages_payload
    )

    raw_text = response.choices[0].message.content

    # Convert to JSON
    try:
        output_json = json.loads(raw_text)
    except json.JSONDecodeError:
        raise ValueError(
            f"Model output is not valid JSON.\nRaw output:\n{raw_text}"
        )

    # Validate output JSON
    validate_output(output_json)

    return output_json
