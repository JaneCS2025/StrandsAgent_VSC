# hooks_agent.py
# Hooks = little functions that Strands runs automatically at special moments,
# for example "just before a tool runs" or "just after a tool runs".

import time
from strands import Agent, tool
from strands.models.ollama import OllamaModel
from strands.hooks import (BeforeInvocationEvent, AfterInvocationEvent,
                           BeforeToolCallEvent, AfterToolCallEvent)


# ---------- The tool (our calculator) ----------
@tool
def calculator(a: float, b: float, operation: str = "add") -> str:
    """Perform a math operation on two numbers.

    Args:
        a: First number
        b: Second number
        operation: One of "add", "subtract", "multiply", "divide", "power"
    """
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        result = a / b if b != 0 else "Error: division by zero"
    elif operation == "power":
        result = a ** b
    else:
        result = f"Unknown operation: {operation}"
    return str(result)


# ---------- Hook 1: a stopwatch for the whole question ----------
start_time = 0

def start_stopwatch(event: BeforeInvocationEvent):
    global start_time
    start_time = time.time()
    print("\n[HOOK] Question received. Stopwatch started.")

def stop_stopwatch(event: AfterInvocationEvent):
    print(f"\n[HOOK] Finished in {time.time() - start_time:.1f} seconds.")


# ---------- Hook 2: a reporter that shows every tool call ----------
def before_tool(event: BeforeToolCallEvent):
    name = event.tool_use["name"]
    inputs = event.tool_use["input"]
    print(f"\n[HOOK] The agent wants to use '{name}' with {inputs}")

def after_tool(event: AfterToolCallEvent):
    answer = event.result["content"][0]["text"]
    print(f"[HOOK] The tool answered: {answer}")


# ---------- Hook 3: a fixer for small-model mistakes ----------
NICKNAMES = {"plus": "add", "+": "add", "minus": "subtract", "-": "subtract",
             "times": "multiply", "*": "multiply", "x": "multiply",
             "divided by": "divide", "/": "divide", "^": "power", "**": "power"}

def fix_operation(event: BeforeToolCallEvent):
    op = str(event.tool_use["input"].get("operation", "add")).lower().strip()
    if op in NICKNAMES:
        print(f"[HOOK] Fixed the operation: '{op}' -> '{NICKNAMES[op]}'")
        event.tool_use["input"]["operation"] = NICKNAMES[op]


# ---------- Hook 4: a safety guard ----------
def safety_guard(event: BeforeToolCallEvent):
    inputs = event.tool_use["input"]
    if inputs.get("operation") == "power" and abs(float(inputs.get("b", 0))) > 1000:
        print("[HOOK] BLOCKED: that power is too big for our computer!")
        event.cancel_tool = "Blocked by the safety guard: the power must be 1000 or less."


# ---------- Build the agent with all the hooks ----------
model = OllamaModel(host="http://localhost:11434", model_id="qwen3:1.7b")

agent = Agent(
    model=model,
    tools=[calculator],
    system_prompt="You are a maths helper. ALWAYS use the calculator tool for arithmetic.",
    hooks=[start_stopwatch, stop_stopwatch,          # Hook 1
           before_tool, after_tool,                   # Hook 2
           fix_operation,                             # Hook 3
           safety_guard],                             # Hook 4
    callback_handler=None,                            # quiet: only our hooks print
)

# result = agent("What is 1234 times 5678?")
# print("\nAgent:", result)

# Try next:
agent("What is 2 to the power of 5000?")     # the safety guard should block it
print("\nAgent:", result)