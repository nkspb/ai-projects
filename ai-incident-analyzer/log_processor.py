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