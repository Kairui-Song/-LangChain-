import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import time
import logging
from redis_queue import task_queue
from core.agent_manager import agent_manager

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class SimpleWorker:
    """简单Worker进程"""

    def __init__(self, worker_id: int = 1):
        self.worker_id = worker_id
        self.running = True
        self.agent_manager = None

    def start(self):
        """启动Worker"""
        logger.info(f"Worker {self.worker_id} 启动")
        self.agent_manager = agent_manager

        while self.running:
            try:
                # 获取任务
                task = task_queue.get_task(timeout=2)

                if task:
                    self.process_task(task)

            except KeyboardInterrupt:
                break
            except Exception as e:
                logger.error(f"Worker错误: {e}")
                time.sleep(1)

        logger.info(f"Worker {self.worker_id} 停止")

    def process_task(self, task: dict):
        """处理任务"""
        task_id = task['task_id']
        task_type = task['type']
        data = task['data']

        logger.info(f"处理任务 {task_id[:8]}: {task_type}")

        try:
            task_queue.update_task_status(task_id, 'processing')

            if task_type == 'chat':
                question = data.get('question', '')
                documents = data.get('documents', {})

                # 设置文档并处理
                self.agent_manager.set_documents(documents)
                answer = self.agent_manager.process_sync(question)

                task_queue.update_task_status(task_id, 'completed', answer)
                logger.info(f"任务 {task_id[:8]} 完成")

        except Exception as e:
            logger.error(f"任务失败: {e}")
            task_queue.update_task_status(task_id, 'failed', str(e))


if __name__ == '__main__':
    worker = SimpleWorker()
    try:
        worker.start()
    except KeyboardInterrupt:
        print("\nWorker停止")