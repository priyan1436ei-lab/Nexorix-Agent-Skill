"""Offline preflight validator; does not execute or authorize actions."""
import json
import sys

READ_ONLY = {"list_files", "read_file", "inspect_system", "search_local"}
REVIEW = {"write_file", "delete_file", "run_command", "install", "send_message", "browser_submit"}

def validate(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get("steps"), list):
        raise ValueError("Expected an object with a steps list")
    steps = plan["steps"]
    if not 1 <= len(steps) <= 25:
        raise ValueError("Expected 1 to 25 steps")
    results = []
    for index, step in enumerate(steps, 1):
        if not isinstance(step, dict) or not isinstance(step.get("tool"), str):
            raise ValueError(f"Invalid step {index}")
        tool = step["tool"]
        status = "preflight-only" if tool in READ_ONLY else "review-required" if tool in REVIEW else "blocked"
        results.append({"step": index, "tool": tool, "status": status})
    return results

def main():
    if len(sys.argv) != 2:
        print("Usage: python check_plan.py plan.json", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as stream:
            results = validate(json.load(stream))
        print(json.dumps(results, indent=2))
        return 0 if all(r["status"] == "preflight-only" for r in results) else 1
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
