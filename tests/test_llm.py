import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from llm.model import get_planner_llm

llm = get_planner_llm()

try:
    response = llm.invoke(
        "Classify this question. Reply with exactly SQL.\n"
        "Question: How many rows are in the dataset?"
    )

    print("CONTENT:", repr(response.content))
    print("METADATA:", response.response_metadata)
    print("USAGE:", response.usage_metadata)

except Exception as e:
    print("LLM ERROR:", repr(e))
