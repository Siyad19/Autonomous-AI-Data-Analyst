
from graph.state import AnalystState
from llm.model import get_explanation_llm
from prompts.explanation_prompt import get_explanation_prompt


def explanation_agent(state: AnalystState):

    question = state["question"]
    result = state.get("result", "")

    print("\n========== EXPLANATION AGENT ==========")
    print("INPUT RESULT:", repr(result))

    llm = get_explanation_llm()

    prompt = get_explanation_prompt(
        question,
        result
    )

    response = llm.invoke(prompt)

    print("RAW LLM RESPONSE:", repr(response.content))

    content = response.content

    if isinstance(content, list):
        content = " ".join(
            item["text"]
            for item in content
            if isinstance(item, dict)
            and item.get("type") == "text"
        )

    final_result = str(content).strip()

    if not final_result:
        raise ValueError(
            "Explanation LLM returned an empty response."
        )

    print("FINAL EXPLANATION:", final_result)
    print("=======================================")

    return {
        "explanation": final_result
    }
