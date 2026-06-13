import streamlit as st
from agents.ticket_triage_agent import triage_ticket, SAMPLE_TICKETS


st.set_page_config(
    page_title="GTM AgentOps AI",
    page_icon="🤖",
    layout="wide"
)


st.title("GTM AgentOps AI")
st.caption("AI-assisted GTM Systems support triage prototype for HubSpot, RevOps, integrations, and documentation workflows.")


with st.sidebar:
    st.header("Prototype Scope")
    st.write(
        """
        This prototype simulates how an AI-assisted GTM Systems Admin can triage
        tier-1 support tickets and recommend next steps.
        """
    )

    st.subheader("Mapped to Role")
    st.markdown(
        """
        - HubSpot admin support  
        - GTM systems queue triage  
        - Integration health checks  
        - Data hygiene  
        - DealHub / quote support  
        - Documentation and SOP creation  
        - AI-assisted admin workflows  
        """
    )

    st.subheader("Current Version")
    st.write("MVP 1.0 — rule-based dynamic triage engine")


st.divider()

left, right = st.columns([1.1, 1])

with left:
    st.subheader("1. Enter a GTM Systems Ticket")

    sample_ticket = st.selectbox(
        "Try a sample ticket",
        [""] + SAMPLE_TICKETS
    )

    ticket_text = st.text_area(
        "Support ticket description",
        value=sample_ticket,
        height=170,
        placeholder="Example: New AE cannot access HubSpot company records and deal owner is not syncing..."
    )

    triage_button = st.button("Run GTM Triage", type="primary")


with right:
    st.subheader("What this agent does")
    st.write(
        """
        The agent classifies the request, estimates priority, identifies affected systems,
        recommends troubleshooting steps, creates clarifying questions, and suggests documentation.
        """
    )

    st.info(
        "Interview angle: This shows how AI can reduce repetitive GTM admin work while keeping human review and governance in place."
    )


if triage_button:
    if not ticket_text.strip():
        st.warning("Please enter a ticket description first.")
    else:
        result = triage_ticket(ticket_text)

        st.divider()
        st.subheader("2. Triage Result")

        metric_col1, metric_col2, metric_col3 = st.columns(3)

        with metric_col1:
            st.metric("Category", result["category"])

        with metric_col2:
            st.metric("Priority", result["priority"])

        with metric_col3:
            st.metric("Confidence", f"{result['confidence']}%")

        st.subheader("Affected Systems")
        st.write(", ".join(result["systems"]))

        st.subheader("Business Impact")
        st.write(result["impact"])

        if result["matched_keywords"]:
            st.subheader("Matched Signals")
            st.write(", ".join(result["matched_keywords"]))

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Clarifying Questions")
            for question in result["questions"]:
                st.markdown(f"- {question}")

        with col2:
            st.subheader("Tier-1 Troubleshooting Steps")
            for step in result["steps"]:
                st.markdown(f"- {step}")

        st.subheader("Escalation Guidance")
        st.write(result["escalation"])

        st.subheader("Suggested Documentation")
        st.write(result["sop"])

        st.subheader("Interview Talking Point")
        st.success(result["talking_point"])

        st.divider()
        st.caption(
            "Note: This MVP uses deterministic logic first. A future version can connect to Claude/OpenAI for advanced reasoning, ticket summarization, and SOP generation."
        )