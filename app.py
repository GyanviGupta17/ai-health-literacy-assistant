from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Prescription(BaseModel):
    text: str

@app.post("/explain")
def explain_prescription(data: Prescription):
    lines = data.text.split("\n")
    output = []

    for line in lines:
        if "paracetamol" in line.lower():
            output.append("Paracetamol reduces fever and pain. Take after food.")
        elif "pantoprazole" in line.lower():
            output.append("Pantoprazole reduces stomach acid. Take before food.")
        else:
            output.append("Follow doctor’s instructions carefully.")

    return {"result": "\n\n".join(output)}