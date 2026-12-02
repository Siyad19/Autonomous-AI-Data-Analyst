
from graph.state import AnalystState
from prompts.planner_prompt import get_planner_prompt
from llm.model import get_planner_llm
import re

def planner_agent(state: AnalystState):

    question = state["question"]
    schema = state["schema"]

    llm = get_planner_llm()

    prompt = get_planner_prompt(question, schema)

    response = llm.invoke(prompt)

    content = response.content

    if not content:
        raise ValueError("Planner returned an empty response")

    # Handle structured responses
    if isinstance(content, list):
        content = " ".join(
            item["text"]
            for item in content
            if isinstance(item, dict)
            and item.get("type") == "text"
        )

    content = str(content).strip().upper()

    print("RAW PLANNER RESPONSE:", repr(content))

    # Remove markdown formatting
    content = content.replace("```TEXT", "")
    content = content.replace("```", "")
    content = content.replace("`", "").strip()

    # Extract valid task type
    match = re.search(
        r"\b(SQL|PYTHON|VISUALIZATION|EDA|OUT_OF_SCOPE)\b",
        content
    )

    if not match:
        raise ValueError(
            f"Invalid planner response: {repr(content)}"
        )

    task_type = match.group(1)

    allowed_tasks = [
        "SQL",
        "PYTHON",
        "VISUALIZATION",
        "EDA",
        "OUT_OF_SCOPE"
    ]

    if task_type not in allowed_tasks:
        raise ValueError(
            f"Invalid planner response: {task_type}"
        )

    print("SELECTED TASK:", task_type)

    return {
        "task_type": task_type
    }
