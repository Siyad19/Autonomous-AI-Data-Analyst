from graph.state import AnalystState

def router_task(state: AnalystState):

    task_type = state.get("task_type")

    print("DEBUG - Planner task_type:", repr(task_type))
    print("DEBUG - Full state:", state)

    if task_type == "SQL":
        return "sql"
    elif task_type == "PYTHON":
        return "python"
    elif task_type == "VISUALIZATION":
        return "visualize"
    elif task_type == "EDA":
        return "eda"
    elif task_type == "OUT_OF_SCOPE":
        return "out_of_scope"
    else:
        raise ValueError(
            f"Unknown task type: {repr(task_type)}"
        )