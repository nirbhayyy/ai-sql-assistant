from langgraph.graph import MessagesState

class SQLAgentState(MessagesState):
    sql_attempts: int
    failed_queries: list[str]
    last_sql: str
    last_error: str
    sql_success: bool
    error_type: ErrorType
    retry_allowed: bool