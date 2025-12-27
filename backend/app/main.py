from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
import uuid

from .models import (
    ScenarioTemplate,
    ScriptInput,
    SummaryResponse,
    ScenarioCreateRequest,
    ScriptUpdateRequest,
    ScenarioPage
)
from .llm_service import get_llm_service
from .scenario_templates import get_template, get_all_templates

app = FastAPI(
    title="Senaryo Yazım Aracı API",
    description="LLM destekli senaryo yazım aracı backend servisi",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

active_scenarios: Dict[str, dict] = {}

@app.get("/")
async def root():
    return {"message": "Senaryo Yazım Aracı API'sine Hoş Geldiniz!"}

@app.get("/templates", response_model=List[ScenarioTemplate])
async def list_templates():
    return get_all_templates()

@app.get("/templates/{template_id}", response_model=ScenarioTemplate)
async def get_template_by_id(template_id: str):
    template = get_template(template_id)
    if not template:
        raise HTTPException(status_code=404, detail="Şablon bulunamadı")
    return template

@app.post("/scenarios/create")
async def create_scenario(request: ScenarioCreateRequest):
    scenario_id = str(uuid.uuid4())
    
    template = None
    if request.template_id:
        template = get_template(request.template_id)
        if not template:
            raise HTTPException(status_code=404, detail="Şablon bulunamadı")
    
    scenario = {
        "id": scenario_id,
        "title": request.title,
        "genre": request.genre,
        "pages": [page.dict() for page in template.pages] if template else [],
        "scripts": {},
        "created_at": str(uuid.uuid1())
    }
    
    active_scenarios[scenario_id] = scenario
    return {"scenario_id": scenario_id, "scenario": scenario}

@app.get("/scenarios/{scenario_id}")
async def get_scenario(scenario_id: str):
    if scenario_id not in active_scenarios:
        raise HTTPException(status_code=404, detail="Senaryo bulunamadı")
    return active_scenarios[scenario_id]

@app.post("/scenarios/{scenario_id}/update-script")
async def update_script(scenario_id: str, request: ScriptUpdateRequest):
    if scenario_id not in active_scenarios:
        raise HTTPException(status_code=404, detail="Senaryo bulunamadı")
    
    scenario = active_scenarios[scenario_id]
    scenario["scripts"][str(request.page_number)] = request.content
    
    return {"success": True, "message": "Script güncellendi"}

@app.post("/ai/analyze", response_model=SummaryResponse)
async def analyze_and_suggest(input_data: ScriptInput):
    if input_data.scenario_id not in active_scenarios:
        raise HTTPException(status_code=404, detail="Senaryo bulunamadı")
    
    scenario = active_scenarios[input_data.scenario_id]
    llm = get_llm_service()
    
    current_page = None
    for page in scenario["pages"]:
        if page["page_number"] == input_data.current_page:
            current_page = page
            break
    
    page_context = current_page["content"] if current_page else ""
    
    all_scripts = []
    for i in range(1, input_data.current_page + 1):
        if str(i) in scenario["scripts"]:
            all_scripts.append(scenario["scripts"][str(i)])
    
    page_summary = llm.generate_page_summary(
        input_data.user_input or page_context,
        input_data.current_page
    )
    
    overall_summary = llm.generate_overall_summary(all_scripts) if all_scripts else "Henüz yazılmış bir script bulunmamaktadır. İlk sayfanızı yazmaya başlayın!"
    
    suggestion = llm.generate_suggestion(
        input_data.user_input,
        all_scripts,
        page_context
    )
    
    return SummaryResponse(
        page_summary=page_summary,
        overall_summary=overall_summary,
        suggestion=suggestion
    )

@app.get("/ai/quick-summary/{scenario_id}/{page_number}")
async def quick_summary(scenario_id: str, page_number: int):
    if scenario_id not in active_scenarios:
        raise HTTPException(status_code=404, detail="Senaryo bulunamadı")
    
    scenario = active_scenarios[scenario_id]
    llm = get_llm_service()
    
    script_content = scenario["scripts"].get(str(page_number), "")
    
    if not script_content:
        return {"summary": "Bu sayfa henüz yazılmamış."}
    
    summary = llm.generate_page_summary(script_content, page_number)
    return {"summary": summary}

@app.delete("/scenarios/{scenario_id}")
async def delete_scenario(scenario_id: str):
    if scenario_id not in active_scenarios:
        raise HTTPException(status_code=404, detail="Senaryo bulunamadı")
    
    del active_scenarios[scenario_id]
    return {"success": True, "message": "Senaryo silindi"}

@app.get("/scenarios")
async def list_scenarios():
    return list(active_scenarios.values())
