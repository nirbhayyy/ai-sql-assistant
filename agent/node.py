from langchain_core.messages import AIMessage, ToolMessage

from agent.state import SQLAgentState
from agent.utils import parse_mcp_response
from agent.error_classifier import classify_error

def track_sql_execution(state: SQLAgentState):

    messages = state["messages"]

    sql_attempts = state.get("sql_attempts", 0)
    failed_queries = list(state.get("failed_queries", []))
    last_sql = state.get("last_sql", "")
    last_error = state.get("last_error", "")
    sql_success = state.get("sql_success", False)

    tool_messages = []

    for message in reversed(messages):

        if isinstance(message, ToolMessage):
            tool_messages.append(message)
        else:
            break

    tool_messages.reverse()

    for message in tool_messages:

        if message.name != "execute_sql":
            continue

        sql_attempts += 1

        for previous in reversed(messages):

            if isinstance(previous, AIMessage):

                for call in previous.tool_calls:

                    if call["id"] == message.tool_call_id:

                        last_sql = call["args"].get("sql", "")
                        break

                else:
                    continue

                break

        result = parse_mcp_response(message.content)

        sql_success = result.get("success") is True

        if sql_success:
            last_error = ""

        else:
            last_error = result.get("error", "Unknown error")

            if last_sql not in failed_queries:
                failed_queries.append(last_sql)

    error_type=classify_error(last_error)
    retry_allow=(
        sql_attempts>0
        and not sql_success 
        and error_type=='correctable'
    )
    
    return {
        "sql_attempts": sql_attempts,
        "failed_queries": failed_queries,
        "last_sql": last_sql,
        "last_error": last_error,
        "sql_success": sql_success,
        "error_type": error_type,
        "retry_allowed": retry_allow
    }