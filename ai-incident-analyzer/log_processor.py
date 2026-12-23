import re

# Create a reusable pattern for heuristic filtering
ERROR_PATTERN = re.compile(
    r"error|failed|exception|timeout|denied|refused",
    re.IGNORECASE
)

def preprocess_log(
    log_text: str,
    context: int = 2,
    tail: int = 5
) -> str:

    lines = log_text.splitlines()

    # Using set for line indices because error lines with context
    # can overlap, and this way we avoid duplicates
    selected_indices = set()

    for i, line in enumerate(lines):
        if ERROR_PATTERN.search(line):
            start = max(0, i - context)
            end = min(len(lines), i + context + 1)

            selected_indices.update(range(start, end))

    tail_start = max(0, len(lines) - tail)

    selected_indices.update(
        range(tail_start, len(lines))
    )

    # Set doesn't guarantee ordering so we sort it
    selected_lines = [
        lines[i] for i in sorted(selected_indices)
    ]

    return "\n".join(selected_lines)

def limit_log(log_text: str, max_chars: int = 3000) -> str:
    """
    Accomodate for the context window size. 
    It guarantees a character limit (NOT token limit)
    """
    if len(log_text) <= max_chars:
        return log_text

    marker = "\n[... log truncated ...]\n"

    if max_chars <= len(marker):
        raise ValueError("Character budget is too small")

    available = max_chars - len(marker)

    # Allocating 1/3 of budget to beginning, 2/3 to end of log
    head_size = available // 3
    tail_size = available - head_size

    head = log_text[:head_size]
    tail = log_text[-tail_size:]

    return head + marker + tail