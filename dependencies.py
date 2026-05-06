"""Dependency injection for FastAPI"""
from typing import Dict, Optional
from app.memory.session_manager import SessionManager, DocumentSessionManager

# 全局实例
_session_manager = None
_document_manager = None


def get_session_manager() -> SessionManager:
    """获取会话管理器实例（单例）"""
    global _session_manager
    if _session_manager is None:
        _session_manager = SessionManager()
    return _session_manager


def get_document_store() -> DocumentSessionManager:
    """获取文档存储实例（单例）"""
    global _document_manager
    if _document_manager is None:
        _document_manager = DocumentSessionManager()
    return _document_manager


class Dependencies:
    """依赖注入容器"""

    def __init__(self):
        self.session_manager = get_session_manager()
        self.document_store = get_document_store()

    @staticmethod
    def get_session_id(session_id: Optional[str] = None) -> str:
        """获取或创建会话ID"""
        manager = get_session_manager()
        if session_id:
            session = manager.get_session(session_id)
            if session:
                return session_id
        return manager.create_session()


# 创建全局依赖实例
dependencies = Dependencies()