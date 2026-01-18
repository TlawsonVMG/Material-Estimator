from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from models import EstimateInput
from estimator import calculate_estimate

app = FastAPI(title="Roofing Estimator")

# Serve static files (index.html, CSS, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Allow front-end JS to call API (if needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for local dev, allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve index.html at root
@app.get("/", response_class=HTMLResponse)
async def root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


# Endpoint for POST estimates
@app.post("/estimate")
async def estimate(job: EstimateInput):
    """
    Receives EstimateInput data and returns calculated estimate.
    """
    # Optional: print received data for debugging
    print("Received job:", job)

    result = calculate_estimate(job)
    return {"estimate": result}
