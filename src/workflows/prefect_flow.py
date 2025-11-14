try:
    
    from prefect import flow, task
except Exception:
    # Allow running tests without prefect installed by providing no-op decorators
    def task(fn=None, **kwargs):
        def _decorator(f):
            return f
        if fn:
            return fn
        return _decorator

    def flow(fn=None, **kwargs):
        def _decorator(f):
            return f
        if fn:
            return fn
        return _decorator
from typing import List
from src.agents import problem_agent, client_agent, outreach_agent, requirements_agent
from src.agents import planning_agent
from src.agents import development_agent, delivery_agent, revision_agent, invoicing_agent
from src.models.schemas import Opportunity, Prospect
from src.storage.store import save_artifact
from src.validators.validators import (
    validate_opportunities,
    validate_prospects,
    validate_outreach,
    validate_requirements,
    validate_plan,
    validate_dev,
    validate_delivery,
    validate_revision,
    validate_invoice,
)
from uuid import UUID


@task
def task_identify_problems(industry: str, keywords: List[str]) -> List[Opportunity]:
    ops = problem_agent.identify_problems(industry=industry, keywords=keywords)
    return ops


@task
def task_find_clients(op: Opportunity):
    prospects = client_agent.find_clients(op)
    return prospects


@task
def task_outreach(prospect: Prospect):
    return outreach_agent.send_outreach(prospect)


@task
def task_gather_requirements(meeting_info: dict):
    return requirements_agent.gather_requirements(meeting_info)


@flow
def run_project_flow(project_id: UUID, industry: str = None, keywords: List[str] = None):
    """Orchestrates steps 1-4 for a single project (demo scaffold)."""
    # Support both Prefect task.submit() runs and plain function calls (for test env without Prefect)
    if hasattr(task_identify_problems, "submit"):
        opportunities = task_identify_problems.submit(industry=industry, keywords=keywords).result()
    else:
        opportunities = task_identify_problems(industry=industry, keywords=keywords)
    if not opportunities:
        return {"error": "no_opportunities"}

    # validate opportunities
    if not validate_opportunities(opportunities):
        return {"error": "opportunity_validation_failed"}

    op = opportunities[0]
    # persist opportunity artifact
    op_path = save_artifact(str(project_id), 1, "opportunity", op.dict())

    if hasattr(task_find_clients, "submit"):
        prospects = task_find_clients.submit(op).result()
    else:
        prospects = task_find_clients(op)
    if not prospects:
        return {"error": "no_prospects"}

    if not validate_prospects(prospects):
        return {"error": "prospect_validation_failed"}

    # persist prospects
    prospects_path = save_artifact(str(project_id), 2, "prospects", {"prospects": [p.dict() for p in prospects]})

    # outreach to first prospect for demo
    if hasattr(task_outreach, "submit"):
        outreach = task_outreach.submit(prospects[0]).result()
    else:
        outreach = task_outreach(prospects[0])
    outreach_path = save_artifact(str(project_id), 3, "outreach", outreach.dict())

    if validate_outreach(outreach):
        if hasattr(task_gather_requirements, "submit"):
            reqs = task_gather_requirements.submit(outreach.scheduled_meeting).result()
        else:
            reqs = task_gather_requirements(outreach.scheduled_meeting)
        if validate_requirements(reqs):
            reqs_path = save_artifact(str(project_id), 4, "requirements", reqs.dict())
        else:
            reqs = None
            reqs_path = None
    else:
        reqs = None
        reqs_path = None
    # Step 5: Project Planning (only if we have validated requirements)
    plan = None
    plan_path = None
    if reqs:
        # create plan
        plan = planning_agent.create_project_plan(reqs)

        # validate plan
        if validate_plan(plan):
            plan_path = save_artifact(str(project_id), 5, "project_plan", plan.dict())
        else:
            plan = None
            plan_path = None

    # Step 6: Development
    dev = None
    dev_path = None
    if plan:
        dev = development_agent.develop_solution(plan)
        if validate_dev(dev):
            dev_path = save_artifact(str(project_id), 6, "development", dev.dict())
        else:
            dev = None
            dev_path = None

    # Step 7: Delivery
    delivery = None
    delivery_path = None
    if dev:
        delivery = delivery_agent.deliver_solution(dev, env="staging")
        if validate_delivery(delivery):
            delivery_path = save_artifact(str(project_id), 7, "delivery", delivery.dict())
        else:
            delivery = None
            delivery_path = None

    # Step 8: Revision
    revision = None
    revision_path = None
    if delivery:
        revision = revision_agent.handle_revisions(delivery, feedback=["initial feedback"]) 
        if validate_revision(revision):
            revision_path = save_artifact(str(project_id), 8, "revision", revision.dict())
        else:
            revision = None
            revision_path = None

    # Step 9: Invoicing
    invoice = None
    invoice_path = None
    if plan:
        invoice = invoicing_agent.generate_invoice(plan, paid=False)
        if validate_invoice(invoice):
            invoice_path = save_artifact(str(project_id), 9, "invoice", invoice.dict())
        else:
            invoice = None
            invoice_path = None

    return {
        "project_id": str(project_id),
        "opportunity": op.dict(),
        "opportunity_artifact": op_path,
        "prospect": prospects[0].dict(),
        "prospects_artifact": prospects_path,
        "outreach": outreach.dict(),
        "outreach_artifact": outreach_path,
        "requirements": reqs.dict() if reqs else None,
        "requirements_artifact": reqs_path,
        "project_plan": plan.dict() if plan else None,
        "project_plan_artifact": plan_path,
        "development": dev.dict() if dev else None,
        "development_artifact": dev_path,
        "delivery": delivery.dict() if delivery else None,
        "delivery_artifact": delivery_path,
        "revision": revision.dict() if revision else None,
        "revision_artifact": revision_path,
        "invoice": invoice.dict() if invoice else None,
        "invoice_artifact": invoice_path,
    }
