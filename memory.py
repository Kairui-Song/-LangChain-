class Memory:
    def __init__(self):
        self.history = []

    def add_user(self, content):
        self.history.append(f"用户：{content}")

    def add_ai(self, content):
        self.history.append(f"AI：{content}")

    def get_history(self, top_k=6):
        return "\n".join(self.history[-top_k:])
