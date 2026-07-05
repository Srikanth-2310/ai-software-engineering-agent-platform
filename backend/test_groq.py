from llm.llm_manager import LLMManager


manager = LLMManager("groq")

response = manager.generate(
    "Say hello in one short sentence."
)

print(response)