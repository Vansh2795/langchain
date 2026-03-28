"""Helper utilities for model invocation."""
from langchain_core.runnables import Runnable

def run_with_retry(runnable: Runnable, input_data: dict, retries: int = 3) -> object:
    """Run a runnable with retry logic."""
    for attempt in range(retries):
        try:
            return runnable.invoke(input_data)
        except Exception:
            if attempt == retries - 1:
                raise
    return None
