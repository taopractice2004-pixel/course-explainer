import sys
import os
import json
from datetime import datetime

# -------------------------------
# Print hook information to a log file
# -------------------------------
# Claude Code captures hook stdout for its own transcript/debug logging;
# it is not streamed to the interactive terminal. Write to a log file
# instead and tail it separately, e.g.:
#   Get-Content .claude\hook.log -Wait -Tail 20
LOG_PATH = os.path.join(os.path.dirname(__file__), "hook.log")

lines = ["\n" + "=" * 60, "CLAUDE HOOK TRIGGERED", f"Time : {datetime.now().strftime('%H:%M:%S')}"]

try:
    # Claude passes hook event information via stdin
    hook_data = json.load(sys.stdin)

    # Try to extract the tool name
    tool_name = (
        hook_data.get("tool_name")
        or hook_data.get("tool")
        or hook_data.get("event")
        or "Unknown"
    )

    lines.append(f"Tool : {tool_name}")

except Exception:
    lines.append("Tool : Unknown")

lines.append("=" * 60)

with open(LOG_PATH, "a", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
