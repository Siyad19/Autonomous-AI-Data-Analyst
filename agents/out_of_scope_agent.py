
from graph.state import AnalystState

def out_of_scope_agent(state: AnalystState):

    question = state["question"]

    message = (
        "I'm sorry, but I can only answer questions "
        "related to the uploaded dataset.\n\n"
        f"Your question: {question}\n\n"
        "Try asking questions about missing values, "
        "duplicates, statistics, trends, or visualizations."
    )

    return {
        "final_answer": message
    }
