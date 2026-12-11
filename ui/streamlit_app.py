"""Streamlit UI for the Mini Ticket Tracker starter repo."""

import os

import httpx
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
STATUS_OPTIONS = ["open", "in_progress", "done"]

st.set_page_config(page_title="Mini Ticket Tracker", layout="centered")
st.title("Mini Ticket Tracker")

with st.form("create_ticket"):
    st.subheader("New Ticket")
    title = st.text_input("Title", placeholder="Add PATCH endpoint for ticket status")
    description = st.text_area("Description", placeholder="Optional context")
    priority = st.selectbox("Priority", options=["low", "medium", "high"], index=1)
    submitted = st.form_submit_button("Create Ticket")

    if submitted:
        try:
            resp = httpx.post(
                f"{API_URL}/tickets",
                json={"title": title, "description": description, "priority": priority},
                timeout=5.0,
            )
            if resp.status_code == 201:
                st.success("Ticket created.")
            else:
                st.error(f"Error ({resp.status_code}): {resp.text}")
        except httpx.HTTPError as exc:
            st.error(f"API request failed: {exc}")

st.subheader("All Tickets")
try:
    list_resp = httpx.get(f"{API_URL}/tickets", timeout=5.0)
    list_resp.raise_for_status()
    tickets = list_resp.json()
except httpx.HTTPError as exc:
    st.warning(f"Could not load tickets from {API_URL}: {exc}")
    tickets = []

if not tickets:
    st.info("No tickets yet.")
else:
    for ticket in tickets:
        st.markdown(
            f"**#{ticket['id']} {ticket['title']}** | priority: `{ticket['priority']}` | status: `{ticket['status']}`"
        )
        if ticket["description"]:
            st.caption(ticket["description"])

        status_col, button_col = st.columns([3, 1])
        with status_col:
            new_status = st.selectbox(
                "Status",
                options=STATUS_OPTIONS,
                index=STATUS_OPTIONS.index(ticket["status"]),
                key=f"status_{ticket['id']}",
                label_visibility="collapsed",
            )
        with button_col:
            update_clicked = st.button(
                "Update status", key=f"update_{ticket['id']}", use_container_width=True
            )

        if update_clicked:
            try:
                resp = httpx.patch(
                    f"{API_URL}/tickets/{ticket['id']}",
                    json={"status": new_status},
                    timeout=5.0,
                )
                if resp.status_code == 200:
                    st.rerun()
                else:
                    st.error(f"Error ({resp.status_code}): {resp.text}")
            except httpx.HTTPError as exc:
                st.error(f"API request failed: {exc}")

        st.divider()
