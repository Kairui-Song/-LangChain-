import json
import uuid
import time
from typing import Dict, Any, Optional
from datetime import datetime
from collections import deque
import threading


class MemoryTaskQueue:
    """基于内存的任务队列（不需要Redis）"""

    def __init__(self):
        self.task_queue = deque()
        self.results = {}
        self.statuses = {}
        self.lock = threading.Lock()

    def submit_task(self, task_type: str, data: Dict[str, Any]) -> str:
        """提交任务"""
        task_id = str(uuid.uuid4())
        task = {
            'task_id': task_id,
            'type': task_type,
            'data': data,
            'created_at': datetime.now().isoformat(),
            'status': 'pending'
        }

        with self.lock:
            self.statuses[task_id] = task
            self.task_queue.append(task)

        return task_id

    def get_task(self, timeout: int = 5) -> Optional[Dict]:
        """获取任务（Worker使用）"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            with self.lock:
                if self.task_queue:
                    return self.task_queue.popleft()
            time.sleep(0.1)
        return None

    def update_task_status(self, task_id: str, status: str, result: Any = None):
        """更新任务状态"""
        with self.lock:
            if task_id in self.statuses:
                self.statuses[task_id]['status'] = status
                self.statuses[task_id]['updated_at'] = datetime.now().isoformat()
                if result:
                    self.statuses[task_id]['result'] = result
                    self.results[task_id] = result

    def get_task_result(self, task_id: str, timeout: int = 60) -> Optional[Any]:
        """获取任务结果"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            with self.lock:
                if task_id in self.results:
                    return self.results[task_id]

                if task_id in self.statuses:
                    if self.statuses[task_id]['status'] == 'failed':
                        return {'error': 'Task failed'}

            time.sleep(0.1)

        return {'error': 'Task timeout'}

    def get_queue_length(self) -> int:
        """获取队列长度"""
        with self.lock:
            return len(self.task_queue)

    def clear_queue(self):
        """清空队列"""
        with self.lock:
            self.task_queue.clear()


# 全局任务队列
task_queue = MemoryTaskQueue()