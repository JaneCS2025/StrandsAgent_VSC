# hello_agent.py
from strands import Agent
from strands.models.ollama import OllamaModel

model = OllamaModel(
    host="http://localhost:11434",    # where Ollama is running
    model_id="qwen3:1.7b",            # the model you downloaded
)

agent = Agent(model=model)
agent("What is the capital of Canada?")