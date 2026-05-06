from langchain_ollama import OllamaLLM
from prompt import SYSTEM_PROMPT
from memory import Memory


class HelloAgent:
    def __init__(self, model_name="qwen2.5:0.5b"):
        self.memory = Memory()
        self.system_prompt = SYSTEM_PROMPT
        self.llm = OllamaLLM(model=model_name)

    def think(self, user_input):
        return f"我需要分析用户问题：{user_input}，并给出有用回答"

    def chat(self, user_input):
        self.memory.add_user_message(user_input)
        thought = self.think(user_input)

        prompt = f"""
{self.system_prompt}
思考：{thought}
对话历史：{self.memory.get_history()}
用户：{user_input}
AI："""

        reply = self.llm.invoke(prompt)
        self.memory.add_assistant_message(reply)
        return reply