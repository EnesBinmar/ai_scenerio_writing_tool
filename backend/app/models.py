from pydantic import BaseModel
from typing import List, Optional

class ScenarioPage(BaseModel):
    page_number: int
    title: str
    content: str

class ScenarioTemplate(BaseModel):
    id: str
    title: str
    genre: str
    pages: List[ScenarioPage]

class ScriptInput(BaseModel):
    scenario_id: str
    current_page: int
    user_input: str
    previous_scripts: List[str] = []

class SummaryResponse(BaseModel):
    page_summary: str
    overall_summary: str
    suggestion: str

class ScenarioCreateRequest(BaseModel):
    title: str
    genre: str
    template_id: Optional[str] = None

class ScriptUpdateRequest(BaseModel):
    scenario_id: str
    page_number: int
    content: str
