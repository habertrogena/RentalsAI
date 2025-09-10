from fastapi import FastAPI, File, UploadFile

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Service running 🚀"}

@app.post("/validate")
async def validate(file: UploadFile = File(...)):
    # TODO: Later we’ll add OCR + Equity Bank validation here
    return {"valid": True, "details": "sample extracted data"}

