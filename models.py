from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class TaskType(str, Enum):
    CHAT = "chat"
    SUMMARIZE = "summarize"
    ANALYZE = "analyze"
    EXTRACT = "extract"


class AgentType(str, Enum):
    COORDINATOR = "coordinator"
    RESEARCHER = "researcher"
    ANALYST = "analyst"
    WRITER = "writer"
    SUPERVISOR = "supervisor"


class ChatRequest(BaseModel):
    """聊天请求"""
    question: str = Field(..., description="用户问题", min_length=1, max_length=1000)
    session_id: Optional[str] = Field(None, description="会话ID")
    temperature: Optional[float] = Field(0.3, ge=0, le=1)
    stream: Optional[bool] = Field(False, description="是否流式输出")


class ChatResponse(BaseModel):
    """聊天响应"""
    answer: str
    agent_used: List[str]
    processing_time: float
    context_used: Optional[int] = None
    task_id: Optional[str] = None


class DocumentUploadResponse(BaseModel):
    """文档上传响应"""
    success: bool
    filename: str
    message: str
    document_id: Optional[str] = None
    chunk_count: Optional[int] = None


class TaskStatus(BaseModel):
    """任务状态"""
    task_id: str
    status: str  # pending, processing, completed, failed
    created_at: datetime
    updated_at: Optional[datetime] = None
    result: Optional[Any] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    version: str
    components: Dict[str, str]