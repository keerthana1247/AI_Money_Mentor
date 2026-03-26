from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserData(BaseModel):
    salary: int
    expenses: int

@app.post("/plan")
def generate_plan(data: UserData):
    savings = data.salary - data.expenses

    if data.salary == 0:
        score = 0
    else:
        score = (savings / data.salary) * 100

    if score < 30:
        status = "Poor financial health 😟"
    elif score < 60:
        status = "Average financial health 🙂"
    else:
        status = "Good financial health 😃"

    sip = savings * 0.3 if savings > 0 else 0

    return {
        "message": f"{status} | You can invest ₹{sip} per month."
    }

# AI Chat
@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "").lower()

    if "invest" in user_message:
        reply = "You can invest in SIP, mutual funds, or fixed deposits."
    elif "save" in user_message:
        reply = "Try reducing unnecessary expenses and increase your savings."
    else:
        reply = "I can help you with financial advice!"

    return {"reply": reply}