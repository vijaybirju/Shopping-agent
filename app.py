import os
import tempfile

import streamlit as st

from shopping_agent import agent

st.set_page_config(page_title="AI Shopping Assistant", page_icon="🛒", layout="wide")

st.title("🛒 AI Shopping Assistant")
st.caption("Tell me what you want — I'll search, rate, and order the best match for you.")

# Initialize session state BEFORE sidebar/chat blocks use it
if "messages" not in st.session_state:
    st.session_state.messages = []


def _content_to_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                if "text" in block:
                    parts.append(str(block["text"]))
            else:
                text = getattr(block, "text", None)
                if text:
                    parts.append(str(text))
        return "\n".join(p for p in parts if p)
    return str(content)


def _run_agent_and_store(spinner_text: str) -> None:
    with st.chat_message("assistant"):
        with st.spinner(spinner_text):
            result = agent.invoke({"messages": st.session_state.messages})
            raw_content = result["messages"][-1].content
            response = _content_to_text(raw_content).replace("`", "")
        st.markdown(response.replace("$", r"\$"))
    st.session_state.messages.append({"role": "assistant", "content": response})


# Sidebar — shop by image
with st.sidebar:
    st.header("Shop by Image")
    st.caption("Upload a photo of a product and I'll find similar items in our store.")

    uploaded_file = st.file_uploader(
        "Upload product image", type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded_file:
        st.image(uploaded_file, use_container_width=True)

    if uploaded_file and st.button("Find similar products", use_container_width=True):
        suffix = os.path.splitext(uploaded_file.name)[1] or ".jpg"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.getvalue())
            image_path = tmp.name

        prompt = (
            "I uploaded a product image. Please analyze it and find similar "
            f"products in the store. Image path: {image_path}"
        )
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.pending_image_path = image_path
        st.rerun()

# Render history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "user" and msg["content"].startswith("I uploaded a product image"):
            filename = msg["content"].split("Image path:")[-1].strip()
            st.markdown(f"Searching by image: **{os.path.basename(filename)}**")
        else:
            st.markdown(msg["content"].replace("$", r"\$"))

# Run agent for pending image upload
if (
    st.session_state.messages
    and st.session_state.messages[-1]["role"] == "user"
    and "pending_image_path" in st.session_state
):
    tmp_path = st.session_state.pop("pending_image_path")
    try:
        _run_agent_and_store("Analyzing image and searching…")
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
    st.rerun()

# Text input
if prompt := st.chat_input("e.g. I want organic honey under $15 with 4+ rating"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt.replace("$", r"\$"))

    _run_agent_and_store("Thinking…")
    st.rerun()