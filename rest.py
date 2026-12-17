from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI(title="Kiambu Poultry Egg Tracker API")

egg_records = []

class EggRecordInput(BaseModel):
    shed_name: str = Field(..., json_schema_extra={"example": "Shed A"})
    record_date: date = Field(..., json_schema_extra={"example": "2026-12-05"})
    count: int = Field(..., ge=0, json_schema_extra={"example": 250})

class EggRecord(EggRecordInput):
    id: int

@app.get("/")
def serve_frontend():
    return FileResponse("index.html")

@app.post("/api/eggs", response_model=EggRecord, status_code=201)
def log_eggs(record: EggRecordInput):
    new_record = {
        "id": len(egg_records) + 1,
        "shed_name": record.shed_name,
        "record_date": record.record_date,
        "count": record.count
    }
    egg_records.append(new_record)
    return new_record

@app.get("/api/eggs")
def get_eggs():
    running_total = sum(item["count"] for item in egg_records)
    return {
        "running_total": running_total,
        "total_entries": len(egg_records),
        "records": egg_records
    }
import uvicorn

if __name__ == "__main__":
    uvicorn.run("rest:app", host="127.0.0.1", port=8000, reload=True)
