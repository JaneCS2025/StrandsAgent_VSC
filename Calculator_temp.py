from strands import Agent, tool
from strands.models.ollama import OllamaModel

model = OllamaModel(
    host="http://localhost:11434",    # where Ollama is running
    model_id="qwen3:1.7b",            # the model you downloaded
    additional_args={"think": False},
)

 """Perform a math operation on two numbers.
    Args:
        a: First number
        b: Second number
        operation: One of "add", "subtract", "multiply", "divide", "power"


    Write a function calculator(a, b, operation) that does "add", "subtract", "multiply", "divide" or "power" on a and b.
    If b is 0 when dividing, return "Error: division by zero". For any other operation, return "Unknown operation: <operation>".
    Always return the answer as a STRING, e.g. calculator(6, 7, "multiply") returns "42".
    
"""
   




