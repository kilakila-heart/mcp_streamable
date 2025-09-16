from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import uuid

app = FastAPI()

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有 HTTP 方法
    allow_headers=["*"],  # 允许所有头部
    expose_headers=["Mcp-Session-Id"],  # 允许客户端访问的自定义头
)

# 模拟存储会话信息
sessions = {}


@app.post("/message")
async def handle_message(request: Request):
    session_id = request.headers.get("Mcp-Session-Id")
    if not session_id:
        session_id = str(uuid.uuid4())

    # 获取请求数据
    data = await request.json()
    print(f"Received message: {data}")

    # 模拟处理请求并发送响应
    response_data = {"result": "Request processed"}

    # 返回 JSON 响应，并在头中包含 Mcp-Session-Id
    return JSONResponse(content={"jsonrpc": "2.0", "id": data.get("id"), "result": response_data},
                        headers={"Mcp-Session-Id": session_id})


@app.get("/message")
async def handle_sse(request: Request):
    session_id = request.headers.get("Mcp-Session-Id") or request.query_params.get("Mcp-Session-Id")
    if not session_id:
        raise HTTPException(status_code=400, detail="Session ID is required")

    async def event_generator():
        for i in range(5):
            await asyncio.sleep(1)  # 模拟延迟
            yield f"data: Message {i + 1}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)

