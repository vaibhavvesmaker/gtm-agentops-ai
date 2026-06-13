# GTM AgentOps AI

AI-assisted GTM Systems support triage prototype for HubSpot, RevOps, CRM data hygiene, integration monitoring, quote-to-cash support, and documentation workflows.

## Overview

GTM AgentOps AI is a lightweight prototype designed to simulate how a GTM Systems Admin could use AI-assisted workflows to manage tier-1 support requests across a revenue technology stack.

The first version focuses on modeling the operational logic behind GTM systems support:

* classifying incoming support tickets
* identifying affected systems
* estimating priority
* recommending troubleshooting steps
* generating clarifying questions
* suggesting escalation paths
* recommending documentation or SOP updates

This project was inspired by modern GTM systems roles where RevOps, HubSpot administration, data hygiene, integrations, and AI-assisted automation are increasingly connected.

## Why I Built This

The goal of this prototype is to demonstrate how AI can help GTM Systems and RevOps teams reduce repetitive administrative work while maintaining human review and governance.

Many GTM systems requests follow repeatable patterns:

* a sales rep cannot access a record
* a workflow did not trigger
* a quote or SKU needs to be updated
* a dashboard does not match CRM data
* an integration sync has failed
* CRM records have missing or inconsistent fields

Instead of treating every request manually from scratch, this prototype shows how an AI-assisted triage layer could help classify the issue, guide the admin through first-step troubleshooting, and create reusable documentation.

## Current Version

### MVP 1.0 — Rule-Based Triage Engine

The current version is intentionally lightweight and deterministic. It does not yet connect to live APIs or make autonomous system changes.

This version focuses on understanding the workflow logic first before adding LLM reasoning or production integrations.

## Current Features

* GTM support ticket classification
* Priority detection
* Affected system identification
* Clarifying question generation
* Tier-1 troubleshooting recommendations
* Escalation guidance
* Documentation and SOP suggestions
* Interview-ready talking point generation
* Streamlit demo interface

## Supported Ticket Categories

The prototype can classify common GTM systems requests such as:

* HubSpot workflow issues
* User provisioning and permissions
* CRM data hygiene issues
* Integration health issues
* DealHub / quote-to-cash requests
* Reporting and dashboard requests
* General GTM systems requests

## Example Use Case

Input ticket:

> New AE in EMEA cannot access HubSpot company records and deal owner is not syncing from Salesforce.

Example output:

* Category: User Provisioning / Permissions
* Priority: High
* Affected Systems: HubSpot, Salesforce, GTM systems
* Business Impact: Sales rep may be blocked from accessing account or deal records
* Clarifying Questions:

  * Is this a new user or existing user?
  * What region and team should the user belong to?
  * Is the issue happening in HubSpot only or across multiple tools?
* Suggested Steps:

  * Check user permission set
  * Validate team and region assignment
  * Review record ownership
  * Check integration sync behavior
  * Document issue and resolution

## Tech Stack

* Python
* Streamlit
* Rule-based classification logic
* Modular agent-style file structure

## Project Structure

```text
gtm-agentops-ai/
│
├── app.py
├── requirements.txt
├── README.md
└── agents/
    ├── __init__.py
    └── ticket_triage_agent.py
```

## How to Run Locally

Clone the repository:

```bash
git clone https://github.com/vaibhavvesmaker/gtm-agentops-ai.git
cd gtm-agentops-ai
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

## Role Alignment

This prototype maps to common GTM Systems Admin responsibilities, including:

* HubSpot administration support
* GTM systems support queue triage
* user provisioning and permissions troubleshooting
* CRM data hygiene
* workflow troubleshooting
* integration health checks
* quote-to-cash / CPQ support
* documentation ownership
* AI-assisted admin automation

## Is This Fully Agentic?

Not yet.

The current version is a rule-based MVP that simulates agent-style triage. It is designed to prove the workflow logic before adding live LLM reasoning or API integrations.

A more agentic version would include:

* LLM reasoning using Claude or OpenAI
* tool/function calling
* session memory
* ticket history analysis
* dynamic SOP generation
* CSV-based data hygiene audits
* HubSpot sandbox API integration
* human approval before making system changes

## Roadmap

### Version 1

* Rule-based ticket triage
* Streamlit interface
* Troubleshooting recommendations
* Documentation suggestions

### Version 2

* Add OpenAI or Claude API integration
* Generate dynamic SOPs using LLM reasoning
* Add ticket summarization
* Add AI-generated escalation notes
* Add prompt templates for GTM systems support

### Version 3

* Add HubSpot sandbox API integration
* Pull mock CRM objects
* Simulate field audits
* Identify missing properties and stale deals
* Recommend workflow or property updates

### Version 4

* Add human approval workflow
* Simulate admin actions
* Add audit logs
* Add role-based access concepts
* Expand to DealHub, Gainsight, and support queue integrations

## Interview Positioning

A good way to describe this project:

> I built a lightweight GTM AgentOps prototype to think through how an AI-assisted GTM Systems Admin could triage tier-1 support requests. The first version is rule-based because I wanted to model the operational logic before connecting to APIs or an LLM. It classifies support requests, identifies affected systems, recommends troubleshooting steps, and generates documentation suggestions. The next version would add LLM reasoning and tool integrations, with human approval before any CRM or revenue-impacting system changes.

## Important Note

This project does not connect to any real company systems or production CRM data. It uses simulated ticket logic for demonstration and learning purposes only.
