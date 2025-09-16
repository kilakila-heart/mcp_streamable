import requests

server_url = "http://127.0.0.1:8000/message"

# 发送初始化请求
init_data = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {
            "roots": {
                "listChanged": True
            },
            "sampling": {}
        },
        "clientInfo": {
            "name": "ExampleClient",
            "version": "1.0.0"
        }
    }
}
response = requests.post(server_url, json=init_data)
session_id = response.headers.get("Mcp-Session-Id")
print(f"Session ID: {session_id}")

# 发送普通请求
request_data = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "some_method",
    "params": {
        "_meta": {
            "progressToken": "abc123"
        }
    }
}
response = requests.post(server_url, json=request_data, headers={"Mcp-Session-Id": session_id})
print(f"Response: {response.json()}")

# 监听 SSE 流
print("Listening for SSE messages...")
print("Mcp-Session-Id", session_id)
with requests.get(server_url, headers={"Mcp-Session-Id": session_id}, stream=True) as response:
    for line in response.iter_lines():
        if line:
            decoded_line = line.decode("utf-8")
            print(f"SSE Message: {decoded_line}")

