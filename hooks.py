from strands import Agent, tool
from strands.models.ollama import OllamaModel
from strands.hooks import BeforeToolCallEvent
import random

@tool
def roll_dice(sides: int = 6) -> int:
    """Roll a dice with the given number of sides."""
    return random.randint(1, sides)

def my_first_hook(event: BeforeToolCallEvent): 
    print("HOOK: the agent is about to use", event.tool_use["name"]) # <- WHEN: before a tool runs


model = OllamaModel(host="http://localhost:11434", model_id="qwen3:1.7b")

agent = Agent(model=model, tools=[roll_dice], hooks=[my_first_hook])

agent("Roll a 6-sided dice for me.")