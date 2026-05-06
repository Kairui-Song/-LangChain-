from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os
import uuid

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 存储
session_documents = {}
UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
async def root():
    """返回前端页面"""
    if os.path.exists("frontend/index.html"):
        return FileResponse("frontend/index.html")
    return {"message": "Frontend not found"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/api/documents/upload")
async def upload_file(
        file: UploadFile = File(...),
        session_id: str = Form(None)
):
    """上传文件"""
    if not session_id:
        session_id = str(uuid.uuid4())

    print(f"收到文件: {file.filename}")

    # 读取文件内容
    content = await file.read()
    text = content.decode('utf-8', errors='ignore')

    if not text:
        text = f"文件内容: {file.filename}"

    # 存储
    if session_id not in session_documents:
        session_documents[session_id] = {}
    session_documents[session_id][file.filename] = text

    return {
        "success": True,
        "filename": file.filename,
        "message": f"上传成功！已解析 {len(text)} 字符",
        "session_id": session_id
    }


@app.get("/api/documents/{session_id}")
async def get_documents(session_id: str):
    docs = session_documents.get(session_id, {})
    return {
        "session_id": session_id,
        "documents": [{"name": k, "size": len(v)} for k, v in docs.items()]
    }


@app.post("/api/chat/")
async def chat(question: str = None, session_id: str = None):
    if not question:
        return {"answer": "请输入问题"}

    docs = session_documents.get(session_id, {})
    if not docs:
        return {"answer": "请先上传文档"}

    # 简单回答
    content = "\n".join(docs.values())
    return {"answer": f"根据文档内容：{content[:200]}..."}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)