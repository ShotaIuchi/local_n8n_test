from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, Dict, Optional
import uvicorn

app = FastAPI(title="Android Analyzer Dummy")

class AnalyzeRequest(BaseModel):
    summary: Optional[str] = None
    logs: Optional[str] = None
    extra: Optional[Dict[str, Any]] = None

class AnalyzeResponse(BaseModel):
    status: str
    message: str
    received: AnalyzeRequest

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest):
    # ここはあとでClaude呼び出しに差し替える想定
    dummy_msg = "これはダミー解析結果です。Android用の一次解析サーバーは生きています。"

    if req.summary:
        dummy_msg += f" summary='{req.summary}' を受け取りました。"

    return AnalyzeResponse(
        status="ok",
        message=dummy_msg,
        received=req,
    )

if __name__ == "__main__":
    # ローカルデバッグ用（dockerではCMDで起動）
    uvicorn.run(app, host="0.0.0.0", port=8000)
