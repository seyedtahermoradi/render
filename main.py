from fastapi import FastAPI
import os
from datetime import datetime

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "سلام! API من روی Render اجرا شده!",
        "time": datetime.now().isoformat()
    }

@app.get("/ping")
def ping():
    return {"status": "pong"}

# برای اجرای لوکال (اختیاری)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)