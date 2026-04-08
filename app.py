from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TaskRequest(BaseModel):
    task: str

def run_agent(task: str):
    task_lower = task.lower()

    if "plan" in task_lower:
        return "Plan modu: Bu görev için adım adım bir plan oluşturuyorum."
    elif "özet" in task_lower:
        return "Özet modu: Verilen içeriği kısa ve anlaşılır şekilde özetliyor."
    elif "soru" in task_lower:
        return "Soru çözme modu: Problemi analiz edip çözüm üretiyorum."
    else:
        return f"Genel agent: '{task}' görevi alındı ve işleniyor."

@app.get("/")
def root():
    return {"message": "AI Agent çalışıyor"}

@app.post("/ask")
def ask_agent(request: TaskRequest):
    response = run_agent(request.task)
    return {
        "task": request.task,
        "response": response
    }
