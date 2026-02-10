import re


def extract_error_blocks(raw_log: str) -> list[dict]:
    lines = raw_log.splitlines()
    error_blocks: list[dict] = []
    current_block: list[str] = []
    capturing = False

    error_patterns = [
        re.compile(r"(?i)(error|fatal|exception|traceback|failed|failure)"),
        re.compile(r"exit\s+code\s+[1-9]", re.IGNORECASE),
        re.compile(r"Process completed with exit code [1-9]"),
    ]

    for line in lines:
        is_error_line = any(p.search(line) for p in error_patterns)

        if is_error_line and not capturing:
            capturing = True
            current_block = [line]
        elif capturing:
            if is_error_line or line.strip().startswith(("at ", "File ", "  ", "|")):
                current_block.append(line)
            else:
                error_blocks.append(
                    {
                        "content": "\n".join(current_block),
                        "line_count": len(current_block),
                    }
                )
                current_block = []
                capturing = False

    if current_block:
        error_blocks.append(
            {
                "content": "\n".join(current_block),
                "line_count": len(current_block),
            }
        )

    return error_blocks


def extract_exit_codes(raw_log: str) -> list[int]:
    pattern = re.compile(r"exit\s+code\s+(\d+)", re.IGNORECASE)
    return [int(m.group(1)) for m in pattern.finditer(raw_log) if int(m.group(1)) != 0]


def extract_failing_steps(raw_log: str) -> list[str]:
    pattern = re.compile(r"##\[error\](.+)")
    return [m.group(1).strip() for m in pattern.finditer(raw_log)]


def remove_noise(raw_log: str) -> str:
    noise_patterns = [
        re.compile(r"^\s*$"),
        re.compile(r"^##\[debug\]"),
        re.compile(r"^::debug::"),
        re.compile(r"^\d{4}-\d{2}-\d{2}T.*\[info\]", re.IGNORECASE),
    ]
    lines = raw_log.splitlines()
    cleaned = [line for line in lines if not any(p.match(line) for p in noise_patterns)]
    return "\n".join(cleaned)
