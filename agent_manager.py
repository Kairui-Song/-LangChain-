import requests
import re


class AgentManager:
    def __init__(self):
        self.documents = {}
        self.current_documents = {}

    def set_documents(self, documents):
        """设置文档"""
        self.current_documents = documents

    def process_sync(self, question):
        """同步处理问题"""
        if not self.current_documents:
            return "请先上传文档"

        # 获取第一个文档的内容
        content = list(self.current_documents.values())[0]
        filename = list(self.current_documents.keys())[0]

        # 提取人名
        names = list(dict.fromkeys(re.findall(r'[\u4e00-\u9fff]{2,4}', content)))
        names = [n for n in names if not any(p in n for p in '，。！？；')]

        # 根据问题回答
        if '两个字' in question:
            two = [n for n in names if len(n) == 2]
            return f"两个字的人有：{', '.join(two)}" if two else "没有找到两个字的人名"

        if '三个字' in question:
            three = [n for n in names if len(n) == 3]
            return f"三个字的人有：{', '.join(three)}" if three else "没有找到三个字的人名"

        if '名字' in question:
            return f"找到 {len(names)} 个人名：{', '.join(names)}" if names else "没有找到人名"

        if '总结' in question:
            lines = [l.strip() for l in content.split('\n') if l.strip()]
            return '\n'.join(lines[:5]) if lines else content[:300]

        # 调用 Ollama
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "qwen2.5:0.5b",
                    "prompt": f"根据文档回答：{content[:1000]}\n问题：{question}\n答案：",
                    "stream": False,
                    "options": {"temperature": 0.1}
                },
                timeout=30
            )
            if response.status_code == 200:
                return response.json().get("response", "无法回答")
        except:
            pass

        return f"文档：{filename}\n{content[:200]}..."


# 创建全局实例
agent_manager = AgentManager()