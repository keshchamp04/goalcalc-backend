from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CalculateRequest(BaseModel):
    age: int = Field(gt=0)
    monthlyInvestment: float = Field(gt=0)
    years: int = Field(gt=0)
    returnRate: float = Field(ge=0)


class CalculateResponse(BaseModel):
    futureValue: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/calculate")
def calculate(body: CalculateRequest) -> CalculateResponse:
    monthly_rate = (body.returnRate / 100) / 12
    months = body.years * 12

    if monthly_rate == 0:
        future_value = body.monthlyInvestment * months
    else:
        future_value = (
            body.monthlyInvestment
            * (((1 + monthly_rate) ** months - 1) / monthly_rate)
            * (1 + monthly_rate)
        )

    return CalculateResponse(futureValue=round(future_value, 2))
