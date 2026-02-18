from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import OptionInput, GreeksOutput 
from pricing_engine import BlackScholes

app = FastAPI(title="GreeksLab API", version="1.0.0")

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "GreeksLab API is running"}

@app.post("/calculate", response_model=GreeksOutput)
async def get_greeks(params: OptionInput):
    try:
        results = BlackScholes.calculate(
            S=params.S,
            K=params.K,
            T=params.T,
            r=params.r,
            sigma=params.v,
            option_type=params.type
        )
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)