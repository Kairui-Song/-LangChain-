import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Redis配置
    REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
    REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
    REDIS_DB = int(os.getenv('REDIS_DB', 0))
    REDIS_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}"

    # Celery配置
    CELERY_BROKER_URL = REDIS_URL
    CELERY_RESULT_BACKEND = REDIS_URL

    # Worker配置
    WORKER_CONCURRENCY = int(os.getenv('WORKER_CONCURRENCY', 4))
    WORKER_PREFETCH_MULTIPLIER = 1
    TASK_TIME_LIMIT = 120  # 任务超时时间（秒）
    TASK_SOFT_TIME_LIMIT = 90

    # 模型配置
    MODEL_NAME = os.getenv('MODEL_NAME', 'qwen2.5:0.5b')
    OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434')

    # Flask配置
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

    # 文档存储
    UPLOAD_FOLDER = "docs"
    DOCUMENT_TTL = 3600  # 文档缓存时间（秒）

    # 限流配置
    RATELIMIT_DEFAULT = "100/hour"
    RATELIMIT_STORAGE_URL = REDIS_URL


config = Config()