import streamlit as st
from agents.conversation_agent import ConversationAgent

# Initialize conversation agent and chat history
if "agent" not in st.session_state:
    st.session_state.agent = ConversationAgent()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def format_response(response):
    """Convert agent responses into nice markdown text."""
    if hasattr(response, "dict"):
        data = response.dict()

        if "headlines" in data:  # Trending News Agent
            headlines_md = "\n".join([f"{i}. {h}" for i, h in enumerate(data["headlines"], 1)])
            return f"### 📰 Trending News in {data['topic'].capitalize()}:\n{headlines_md}"

        elif "verdict" in data:  # Fact Checker Agent
            evidence_md = "\n".join(
                [f"{i}. {ev if len(ev) < 250 else ev[:250] + '…'}" for i, ev in enumerate(data["evidence"], 1)]
            )
            return (
                f"### ✅ Claim:\n{data['claim']}\n\n"
                f"### 🔎 Verdict:\n**{data['verdict']}**\n\n"
                f"### 📚 Evidence:\n{evidence_md}"
            )

        elif "summary" in data:  # News Summarizer Agent
            summary_md = "\n".join([f"- {s}" for s in data["summary"]])
            return f"### 📝 Summary:\n{summary_md}"

        else:
            return f"🤖 NewsSense:\n{data}"

    else:
        return f"🤖 NewsSense:\n{response}"

# Page settings
st.set_page_config(page_title="NewsSense", page_icon="📰", layout="centered")

st.title("📰 NewsSense")
st.caption("Your AI-powered multi-agent news assistant")

# Show chat history
for entry in st.session_state.chat_history:
    if entry["role"] == "user":
        st.chat_message("user").markdown(entry["content"])
    else:
        st.chat_message("assistant").markdown(entry["content"])

# Input box at the bottom
if prompt := st.chat_input("Ask about trending news, fact-check a claim, or summarize an article..."):
    # Add user message
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Generate agent response
    with st.chat_message("assistant"):
        try:
            response = st.session_state.agent.route(prompt)
            formatted = format_response(response)
            st.markdown(formatted)
            # Save to history
            st.session_state.chat_history.append({"role": "assistant", "content": formatted})
        except Exception as e:
            error_msg = f"⚠️ Error: {e}"
            st.error(error_msg)
            st.session_state.chat_history.append({"role": "assistant", "content": error_msg})
