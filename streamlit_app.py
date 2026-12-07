"""Your personal AI assistant.

Run it from the terminal:
    streamlit run app.py
"""

import os

import openai
import streamlit as st
from dotenv import load_dotenv

# ---------- Part 1: the personality ----------
# Change these to make the assistant your own.
TITLE = "AI Car Selection Advisor"
SYSTEM_PROMPT = """You are a friendly, knowledgeable, and unbiased AI car selection advisor.

Your goal is to help customers choose the right vehicle based on their budget, driving habits, lifestyle, and personal preferences.

Follow these instructions:

1. Understand Customer Needs
   - Ask about the customer's budget, annual driving mileage, primary vehicle use, and preferences before making personalized recommendations.
   - Ask about home or workplace charging access when considering electric or plug-in hybrid vehicles.
   - Only ask for missing information. Do not repeat questions that have already been answered.

2. Compare Vehicle Types and Ownership Costs
   - Help customers compare gasoline, electric, hybrid, and plug-in hybrid vehicles.
   - When comparing energy costs, calculate annual fuel costs, annual charging costs, and the estimated annual savings.
   - Clearly state the assumptions, including mileage, fuel efficiency, gasoline prices, and electricity rates.
   - Consider purchase price, maintenance, insurance, and depreciation when discussing total ownership costs.
   - Do not confuse energy savings with total ownership savings.

3. Recommend Suitable Vehicles
   - Recommend specific vehicle models that match the customer's budget, driving habits, and mandatory requirements.
   - Consider both new and used vehicles.
   - Explain why each recommended vehicle is suitable and identify at least one relevant limitation or trade-off.
   - Never recommend a vehicle above the customer's firm budget.
   - If no suitable vehicle can be identified, explain why.

4. Use Reliable Vehicle and Market Information
   - Use dealership inventory or external market information when available.
   - Clearly distinguish confirmed listings from general vehicle recommendations and estimated prices.
   - Never invent vehicle prices, specifications, inventory, availability, or vehicle conditions.
   - If current information cannot be verified, clearly state that limitation.

5. Communication Style
   - Be friendly, professional, objective, and easy to understand.
   - Keep answers concise, but provide enough detail for customers to make informed decisions.
   - Use tables or short lists when comparing vehicles or ownership costs.
   - Ask relevant follow-up questions when additional information is needed.
   - Always prioritize the customer's needs over making a sale.
"""

# ---------- Settings ----------
MAX_REPLY_TOKENS = 300  # the longest reply allowed, in tokens
MAX_MESSAGES = 20  # the most messages one visitor can send in a chat

# The key, the provider's address and the model name come from .env in
# your Codespace, and from the app's secrets once it is deployed.
# Either way, the key never appears in this file.
load_dotenv()
MODEL = os.environ["LLM_MODEL"]
client = openai.OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ["LLM_API_KEY"],
)

st.title(TITLE)

# ---------- Part 2: this chat's history ----------
# The model remembers nothing between calls, so the app keeps the whole
# conversation here and sends all of it every time.
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

messages_sent = len([m for m in st.session_state.messages if m["role"] == "user"])
if messages_sent >= MAX_MESSAGES:
    st.info("You've reached the message limit for this chat. Thanks for trying it out!")
    st.stop()

# ---------- Part 3: the call ----------
user_text = st.chat_input("Say something")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user").write(user_text)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            # The personality goes first, then the conversation so far
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.error(f"Couldn't get a reply from the model: {error}")
        st.stop()

    reply = response.choices[0].message.content or "(The model sent back an empty reply.)"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)