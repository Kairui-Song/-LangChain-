import requests
import json


class MultiAgent:
    def __init__(self):
        # Ollama 配置
        self.ollama_url = "http://localhost:11434/api/generate"
        self.model = "qwen2:7b"  # 可以改成你下载的模型: llama3.2, mistral, qwen2:7b
        self.file_content = ""
        self.knowledge_base = []
        print(f"✅ MultiAgent 初始化成功，使用 Ollama 模型: {self.model}")

    def set_file_content(self, content):
        """设置上传的文件内容"""
        self.file_content = content
        if content:
            self.knowledge_base = [content[i:i + 500] for i in range(0, len(content), 500)]
            print(f"📄 已加载文件，共 {len(content)} 字符")

    def ask(self, question):
        """基于文件内容回答问题"""
        if not self.file_content:
            return "请先上传文件，我才能根据文件内容回答您的问题。"

        # 构建提示词
        context = self.file_content[:3000]  # 限制长度

        prompt = f"""你是一个智能助手，根据以下文件内容回答用户的问题。

文件内容：
{context}

用户问题：{question}

请基于以上文件内容回答问题：
1. 如果文件中有相关信息，直接回答
2. 如果没有相关信息，告诉用户没找到
3. 回答要简洁准确

回答："""

        try:
            print(f"🤔 正在询问 Ollama: {question}")

            # 调用 Ollama API
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.3,
                        "num_predict": 500
                    }
                },
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                answer = result.get("response", "没有获得回答")
                print(f"✅ Ollama 回答成功")
                return answer
            else:
                error_msg = f"Ollama 错误: {response.status_code}"
                print(error_msg)
                return f"调用本地模型失败，请确保 Ollama 正在运行。\n{error_msg}"

        except requests.exceptions.ConnectionError:
            return "❌ 无法连接到 Ollama，请确保：\n1. 已安装 Ollama\n2. Ollama 正在运行\n3. 已下载模型（如 qwen2:7b）"
        except Exception as e:
            print(f"❌ 错误: {e}")
            return f"调用失败: {str(e)}"