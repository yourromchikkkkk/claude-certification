import json

try:
    # Works when running as a package module.
    from ..helpers import chat, add_user_message, add_assistant_message
except ImportError:
    # Works when running directly from the prompt_eval notebook directory.
    import sys
    from pathlib import Path

    sys.path.append(str(Path(__file__).resolve().parents[1]))
    from helpers import chat, add_user_message, add_assistant_message

def generate_eval_dataset(anthropic, model, max_tokens):
    prompt = """
Generate a evaluation dataset for a prompt evaluation. The dataset will be used to evaluate prompts
that generate Python, JSON, or Regex specifically for AWS-related tasks. Generate an array of JSON objects,
each representing task that requires Python, JSON, or a Regex to complete.

Example output:
```json
[
    {
        "task": "Description of task",
        "format": "json" or "python" or "regex"
        "solution_criteria": "Criteria for the solution to be evaluated"
    },
    ...additional
]
```

* Focus on tasks that can be solved by writing a single Python function, a single JSON object, or a regular expression.
* Focus on tasks that do not require writing much code

Please generate 3 objects.
"""
    messages = []
    add_user_message(messages, prompt)
    add_assistant_message(messages, "```json")
    answer = chat(anthropic, model, max_tokens, messages, stop_sequences=["```"])
    parsed = json.loads(answer)
    if isinstance(parsed, str):
        return json.loads(parsed)
    return parsed