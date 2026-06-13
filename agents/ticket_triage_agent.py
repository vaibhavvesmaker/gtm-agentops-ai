import re
from typing import Dict, List


CATEGORIES = {
    "HubSpot Workflow Issue": {
        "keywords": [
            "workflow", "trigger", "automation", "enrollment", "re-enrollment",
            "if/then", "branch", "sequence", "email not sending"
        ],
        "systems": ["HubSpot"],
        "impact": "May affect lead routing, lifecycle movement, follow-up timing, or reporting accuracy.",
        "questions": [
            "What workflow is affected?",
            "Is the issue happening for one record or many records?",
            "Did the record meet the enrollment trigger criteria?",
            "Were any workflow changes made recently?"
        ],
        "steps": [
            "Review the workflow enrollment trigger.",
            "Check recent workflow change history.",
            "Test the workflow with a sample record.",
            "Check if suppression or re-enrollment rules are blocking action.",
            "Document the root cause and update the workflow SOP."
        ],
        "escalation": "Escalate to GTM Systems Manager if the workflow affects revenue reporting, lead routing, or multiple regions.",
        "sop": "Create or update a HubSpot Workflow QA Checklist."
    },
    "User Provisioning / Permissions": {
        "keywords": [
            "access", "permission", "user", "seat", "login", "cannot see",
            "new rep", "visibility", "role", "team", "provisioning"
        ],
        "systems": ["HubSpot", "DealHub", "Gainsight", "LinkedIn Sales Navigator"],
        "impact": "May block sales or GTM users from accessing records, tools, accounts, or workflows.",
        "questions": [
            "Is this a new user or existing user?",
            "What team, region, and role should the user belong to?",
            "Which records or objects can they not access?",
            "Is access missing in HubSpot only or across multiple tools?"
        ],
        "steps": [
            "Confirm user role, team, region, and manager.",
            "Review HubSpot permission set and team assignment.",
            "Check record ownership and visibility rules.",
            "Validate access in connected tools if applicable.",
            "Create a provisioning checklist if this is recurring."
        ],
        "escalation": "Escalate if SSO, Workday, or cross-system provisioning is failing.",
        "sop": "Create a New GTM User Provisioning SOP."
    },
    "Data Hygiene Issue": {
        "keywords": [
            "duplicate", "missing field", "bad data", "data quality", "owner missing",
            "lifecycle stage", "incorrect stage", "stale", "dirty data", "field audit"
        ],
        "systems": ["HubSpot", "CRM Database", "Reporting Dashboards"],
        "impact": "May reduce trust in reporting, routing, segmentation, forecasting, and account ownership.",
        "questions": [
            "Which object is affected: contacts, companies, deals, or tickets?",
            "Is this a one-off issue or a recurring pattern?",
            "Which field or property is incorrect?",
            "Is there a workflow or integration creating the bad data?"
        ],
        "steps": [
            "Identify affected object and field.",
            "Check whether the issue is manual, workflow-driven, or integration-driven.",
            "Run a sample audit to find similar records.",
            "Recommend validation rules, required fields, or cleanup workflow.",
            "Document prevention steps."
        ],
        "escalation": "Escalate if bad data is coming from a system integration or affecting executive reporting.",
        "sop": "Create a CRM Data Hygiene Audit Checklist."
    },
    "Integration Health Issue": {
        "keywords": [
            "sync", "integration", "api", "database", "not updating", "mapping",
            "failed", "error", "workday", "salesforce", "gainsight", "dealhub"
        ],
        "systems": ["HubSpot", "Database", "DealHub", "Gainsight", "Workday"],
        "impact": "May cause inaccurate records, broken handoffs, delayed reporting, or failed downstream workflows.",
        "questions": [
            "Which systems are involved?",
            "When did the sync issue start?",
            "Is the issue affecting all records or a subset?",
            "Are there recent field mapping or API changes?"
        ],
        "steps": [
            "Check sync status and recent failures.",
            "Review field mappings between systems.",
            "Identify whether the issue is record-specific or systemic.",
            "Validate timestamps and last successful sync.",
            "Escalate with example records and error details if needed."
        ],
        "escalation": "Escalate to RevOps/Data/Engineering if API failures or mapping logic require backend changes.",
        "sop": "Create an Integration Health Check Runbook."
    },
    "DealHub / Quote-to-Cash Request": {
        "keywords": [
            "quote", "sku", "order form", "terms", "t&c", "pricing",
            "approval", "cpq", "dealhub", "contract"
        ],
        "systems": ["DealHub", "HubSpot", "Finance / Legal Process"],
        "impact": "May affect quote accuracy, sales cycle speed, approval process, or revenue handoff.",
        "questions": [
            "Is this a new SKU, pricing update, or order form change?",
            "Is Legal or Finance approval required?",
            "Does this need to sync back to HubSpot?",
            "Is this blocking an active deal?"
        ],
        "steps": [
            "Clarify quote/SKU/order form requirement.",
            "Confirm approval needs with RevOps, Finance, or Legal.",
            "Check current DealHub configuration.",
            "Test quote output before release.",
            "Document the change and affected process."
        ],
        "escalation": "Escalate if the request affects pricing, legal terms, finance approval, or active enterprise deals.",
        "sop": "Create a Quote SKU / Order Form Change SOP."
    },
    "Reporting / Dashboard Request": {
        "keywords": [
            "dashboard", "report", "metric", "kpi", "forecast", "pipeline",
            "conversion", "revenue", "attribution", "funnel"
        ],
        "systems": ["HubSpot", "Power BI", "CRM Reporting", "Data Warehouse"],
        "impact": "May affect leadership visibility, pipeline tracking, conversion analysis, or forecasting decisions.",
        "questions": [
            "What business question should this report answer?",
            "Who is the audience for the report?",
            "Which fields or objects are required?",
            "How frequently should the report update?"
        ],
        "steps": [
            "Clarify the business decision behind the report.",
            "Identify required objects, properties, and filters.",
            "Validate data quality before building.",
            "Create first version and review with stakeholder.",
            "Document report logic and definitions."
        ],
        "escalation": "Escalate if data model changes or warehouse-level metrics are required.",
        "sop": "Create a Reporting Requirements Intake Template."
    }
}


def clean_text(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9\s/.-]", "", text.lower())


def calculate_priority(ticket: str, category: str) -> str:
    high_keywords = [
        "blocked", "cannot access", "not syncing", "failed", "enterprise deal",
        "closed won", "quote", "order form", "multiple users", "urgent",
        "revenue", "executive", "global"
    ]

    medium_keywords = [
        "workflow", "missing", "incorrect", "dashboard", "field", "owner",
        "routing", "approval"
    ]

    text = clean_text(ticket)

    if any(keyword in text for keyword in high_keywords):
        return "High"

    if category in ["Integration Health Issue", "DealHub / Quote-to-Cash Request"]:
        return "High"

    if any(keyword in text for keyword in medium_keywords):
        return "Medium"

    return "Low"


def detect_category(ticket: str) -> Dict:
    text = clean_text(ticket)
    scores = {}

    for category, config in CATEGORIES.items():
        score = 0
        matched_keywords = []

        for keyword in config["keywords"]:
            if keyword in text:
                score += 1
                matched_keywords.append(keyword)

        scores[category] = {
            "score": score,
            "matched_keywords": matched_keywords
        }

    best_category = max(scores, key=lambda c: scores[c]["score"])
    best_score = scores[best_category]["score"]

    if best_score == 0:
        best_category = "General GTM Systems Request"

        return {
            "category": best_category,
            "priority": "Medium",
            "confidence": 50,
            "matched_keywords": [],
            "systems": ["HubSpot", "GTM Systems"],
            "impact": "The request needs more detail to determine system impact.",
            "questions": [
                "Which system is affected?",
                "Who is impacted?",
                "Is this blocking revenue activity?",
                "When did the issue start?"
            ],
            "steps": [
                "Clarify the business request.",
                "Identify affected system and object.",
                "Determine whether issue is user-specific or system-wide.",
                "Route to the correct GTM Systems owner if needed."
            ],
            "escalation": "Escalate after clarifying affected system, urgency, and business impact.",
            "sop": "Create a General GTM Support Intake Checklist."
        }

    confidence = min(95, 55 + best_score * 12)
    priority = calculate_priority(ticket, best_category)
    config = CATEGORIES[best_category]

    return {
        "category": best_category,
        "priority": priority,
        "confidence": confidence,
        "matched_keywords": scores[best_category]["matched_keywords"],
        "systems": config["systems"],
        "impact": config["impact"],
        "questions": config["questions"],
        "steps": config["steps"],
        "escalation": config["escalation"],
        "sop": config["sop"]
    }


def create_interview_talking_point(result: Dict) -> str:
    return (
        f"This ticket is a good example of how I would approach GTM systems support. "
        f"I would classify it as a {result['category']}, assess the business impact, "
        f"check the affected systems, and use AI to accelerate triage and documentation. "
        f"But I would keep final system changes human-reviewed because CRM, quote, and revenue data need governance."
    )


def triage_ticket(ticket: str) -> Dict:
    result = detect_category(ticket)
    result["talking_point"] = create_interview_talking_point(result)
    return result


SAMPLE_TICKETS = [
    "New AE in EMEA cannot access HubSpot company records and deal owner is not syncing.",
    "Sales manager says the lead routing workflow did not assign new inbound demo requests.",
    "There are duplicate company records and several deals are missing lifecycle stage.",
    "DealHub quote needs a new SKU and updated order form terms for an enterprise customer.",
    "Pipeline dashboard revenue numbers do not match HubSpot deal data.",
    "Gainsight sync failed and customer success cannot see updated company data."
]