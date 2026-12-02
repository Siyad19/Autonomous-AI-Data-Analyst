
from langchain.agents import create_agent

from graph.state import AnalystState
from llm.model import get_eda_llm
from prompts.eda_prompt import get_eda_prompt
from tools.eda_tools import create_eda_tools


def create_eda_agent(llm, df):
    tools = create_eda_tools(df)

    agent = create_agent(
        model=llm,
        tools=tools
    )

    return agent


def eda_agent(state: AnalystState):

    question = state["question"]
    schema = state["schema"]
    df = state["df"]

    # Initialize LLM
    llm = get_eda_llm()

    # Create EDA agent
    agent = create_eda_agent(llm, df)

    # Execute EDA agent
    prompt = get_eda_prompt(schema, "")

    response = agent.invoke({
        "messages": [
            ("system", prompt),
            ("human", question)
        ]
    })

    print("\n========== EDA AGENT EXECUTION ==========")

    for message in response["messages"]:
        print(f"\n--- {message.type.upper()} MESSAGE ---")
        print("CONTENT:", repr(message.content))

        tool_calls = getattr(message, "tool_calls", None)

        if tool_calls:
            print("TOOL CALLS:", tool_calls)

        print(
            "FINISH REASON:",
            getattr(message, "response_metadata", {}).get("finish_reason")
        )

    print("\n==========================================")

    # Extract the final AI response (not a tool-call message)
    analysis = ""

    for message in reversed(response["messages"]):
        if (
            message.type == "ai"
            and message.content
            and not getattr(message, "tool_calls", [])
        ):
            analysis = message.content
            break

    if not analysis:
        raise ValueError("EDA agent failed to generate a final answer.")

    return {
        "result": analysis,
        "explanation": analysis
    }