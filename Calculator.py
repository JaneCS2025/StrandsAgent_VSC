from strands import Agent, tool
from strands.models.ollama import OllamaModel

model = OllamaModel(
    host="http://localhost:11434",    # where Ollama is running
    model_id="qwen3:1.7b",            # the model you downloaded
    additional_args={"think": False},
)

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

def buffered_handler(**kwargs):
    # Only show complete messages, not individual streaming chunks
    if "message" in kwargs and kwargs["message"].get("role") == "assistant":
        content = kwargs["message"].get("content", [])
        for block in content:
            if "text" in block:
                print(block["text"])

# You can define the callback_handler to print the result for that, if callback_handler=None, you need to add print to print final result
# agent = Agent(model=model, tools=[calculator], callback_handler=buffered_handler)
agent = Agent(model=model, tools=[calculator])
agent("what is 2+2 ?")

