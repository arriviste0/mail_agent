from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from uuid import UUID


class Envelope(BaseModel):
    task_id: UUID
    project_id: UUID
    step: int
    inputs: Dict[str, Any]
    status: Optional[str] = "pending"
    outputs: Optional[Dict[str, Any]] = None
    kpis: Optional[Dict[str, Any]] = None
    evidence: Optional[List[str]] = None

    class Config:
        arbitrary_types_allowed = True


class ProjectCreate(BaseModel):
    project_id: UUID
    industry: Optional[str] = None
    keywords: Optional[List[str]] = None


class Opportunity(BaseModel):
    id: str
    title: str
    description: str
    estimated_roi: float


class Prospect(BaseModel):
    id: str
    company: str
    contact_email: Optional[str]
    match_score: float


class OutreachResult(BaseModel):
    prospect_id: str
    status: str
    scheduled_meeting: Optional[dict]


class RequirementsDoc(BaseModel):
    project_goals: List[str]
    success_metrics: List[str]
    must_have: List[str]
    nice_to_have: Optional[List[str]] = []
    timeline_weeks: Optional[int] = None


class Milestone(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    duration_weeks: int


class ProjectPlan(BaseModel):
    plan_id: str
    milestones: List[Milestone]
    total_weeks: int
    estimate_cost_usd: Optional[float] = None


class DevArtifact(BaseModel):
    repo_url: str
    branch: str
    commit: str
    build_status: str


class DeliveryArtifact(BaseModel):
    environment: str
    url: Optional[str]
    deployed_at: Optional[str]


class RevisionRecord(BaseModel):
    issues: List[str]
    fixes_applied: List[str]
    closed: bool


class Invoice(BaseModel):
    invoice_id: str
    amount_usd: float
    due_date: Optional[str]
    paid: bool

