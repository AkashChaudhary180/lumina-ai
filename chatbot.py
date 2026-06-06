# # from dotenv import load_dotenv

# # from langchain_groq import ChatGroq

# # from langchain_core.messages import (
# #     SystemMessage,
# #     HumanMessage,
# #     AIMessage
# # )

# # load_dotenv()

# # llm = ChatGroq(
# #     model="llama-3.3-70b-versatile"
# # )

# # # Store conversation history
# # chat_history = [
# #     SystemMessage(
# #         content="You are a helpful AI assistant."
# #     )
# # ]

# # while True:
# #     user_input = input("You: ")

# #     if user_input.lower() == "exit":
# #         break

# #     # Add user's message to history
# #     chat_history.append(
# #         HumanMessage(content=user_input)
# #     )

# #     # Send complete history to model
# #     response = llm.invoke(chat_history)

# #     print("Bot:", response.content)

# #     # Add AI response to history
# #     chat_history.append(
# #         AIMessage(content=response.content)
# #     )



# import streamlit as st
# from dotenv import load_dotenv

# from langchain_groq import ChatGroq
# from langchain_core.messages import (
#     SystemMessage,
#     HumanMessage,
#     AIMessage
# )

# # =====================================================
# # CONFIG
# # =====================================================

# load_dotenv()

# st.set_page_config(
#     page_title="AkashGPT",
#     page_icon="🤖",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # =====================================================
# # CUSTOM CSS
# # =====================================================

# st.markdown("""
# <style>

# .main {
#     padding-top: 1rem;
# }

# .block-container {
#     max-width: 1100px;
# }

# .chat-title {
#     text-align:center;
#     font-size:3rem;
#     font-weight:700;
#     margin-bottom:0px;
# }

# .chat-subtitle {
#     text-align:center;
#     color:gray;
#     margin-bottom:30px;
# }

# [data-testid="stChatMessage"] {
#     border-radius:16px;
#     padding:10px;
# }

# .stChatInputContainer {
#     padding-bottom:20px;
# }

# </style>
# """, unsafe_allow_html=True)

# # =====================================================
# # SIDEBAR
# # =====================================================

# with st.sidebar:

#     st.title("⚙️ Settings")

#     model_name = st.selectbox(
#         "Choose Model",
#         [
#             "llama-3.3-70b-versatile",
#             "llama3-70b-8192",
#             "llama3-8b-8192"
#         ]
#     )

#     temperature = st.slider(
#         "Temperature",
#         min_value=0.0,
#         max_value=1.5,
#         value=0.7,
#         step=0.1
#     )

#     max_history = st.slider(
#         "History Size",
#         min_value=5,
#         max_value=50,
#         value=20
#     )

#     if st.button("🗑️ Clear Chat"):
#         st.session_state.messages = [
#             SystemMessage(
#                 content="You are a helpful AI assistant."
#             )
#         ]
#         st.rerun()

# # =====================================================
# # MODEL
# # =====================================================

# llm = ChatGroq(
#     model=model_name,
#     temperature=temperature
# )

# # =====================================================
# # SESSION STATE
# # =====================================================

# if "messages" not in st.session_state:

#     st.session_state.messages = [
#         SystemMessage(
#             content="""
# You are AkashGPT.

# You are a highly intelligent AI assistant.
# Give clear, concise and useful answers.

# When giving code:
# - Use proper formatting
# - Explain important parts
# - Prefer modern best practices

# Be friendly and professional.
# """
#         )
#     ]

# # =====================================================
# # HEADER
# # =====================================================

# st.markdown(
#     '<div class="chat-title">🤖 AkashGPT</div>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     '<div class="chat-subtitle">Powered by Groq + LangChain + Llama</div>',
#     unsafe_allow_html=True
# )

# # =====================================================
# # DISPLAY HISTORY
# # =====================================================

# for msg in st.session_state.messages:

#     if isinstance(msg, HumanMessage):

#         with st.chat_message("user"):
#             st.markdown(msg.content)

#     elif isinstance(msg, AIMessage):

#         with st.chat_message("assistant"):
#             st.markdown(msg.content)

# # =====================================================
# # INPUT
# # =====================================================

# prompt = st.chat_input(
#     "Message AkashGPT..."
# )

# if prompt:

#     # Display User Message

#     with st.chat_message("user"):
#         st.markdown(prompt)

#     st.session_state.messages.append(
#         HumanMessage(content=prompt)
#     )

#     # Keep history manageable

#     if len(st.session_state.messages) > max_history:

#         system_msg = st.session_state.messages[0]

#         st.session_state.messages = (
#             [system_msg]
#             + st.session_state.messages[-(max_history-1):]
#         )

#     # Assistant Response

#     with st.chat_message("assistant"):

#         response_placeholder = st.empty()

#         full_response = ""

#         try:

#             for chunk in llm.stream(
#                 st.session_state.messages
#             ):

#                 if chunk.content:

#                     full_response += chunk.content

#                     response_placeholder.markdown(
#                         full_response + "▌"
#                     )

#             response_placeholder.markdown(
#                 full_response
#             )

#             st.session_state.messages.append(
#                 AIMessage(content=full_response)
#             )

#         except Exception as e:

#             st.error(
#                 f"Error: {str(e)}"
#             )

# # =====================================================
# # FOOTER
# # =====================================================

# st.divider()

# st.caption(
#     "Built with Streamlit • LangChain • Groq"
# ) 



import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
import uuid

# -----------------------
# CONFIG
# -----------------------

load_dotenv()

st.set_page_config(
    page_title="Lumina AI",
    page_icon="✨",
    layout="wide"
)

# -----------------------
# CUSTOM CSS
# -----------------------

if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

if st.session_state.theme == "Dark":
    bg = "#0e1117"
    sidebar_bg = "#111827"
    text_color = "white"
else:
    bg = "#ffffff"
    sidebar_bg = "#f3f4f6"
    text_color = "#000000"

st.markdown(f"""
<style>

.stApp {{
    background-color:{bg};
    color:{text_color};
}}

[data-testid="stChatMessage"] {{
    border-radius:16px;
    padding:10px;
}}

.stChatInputContainer {{
    padding-bottom:20px;
}}

.main-title {{
    text-align:center;
    font-size:3rem;
    font-weight:800;
    background:linear-gradient(
        90deg,
        #60a5fa,
        #a855f7
    );
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}}

.chat-subtitle {{
    text-align:center;
    color:gray;
}}

[data-testid="stSidebar"] {{
    background-color:{sidebar_bg};
}}

</style>
""", unsafe_allow_html=True)

# -----------------------
# SESSION STATE
# -----------------------

if "chats" not in st.session_state:

    first_chat = str(uuid.uuid4())

    st.session_state.chats = {
        first_chat: {
            "title": "New Chat",
            "messages": [
                SystemMessage(
                    content="You are Lumina AI, an intelligent assistant."
                )
            ]
        }
    }

    st.session_state.current_chat = first_chat

# -----------------------
# SIDEBAR
# -----------------------

with st.sidebar:

    st.markdown("# 🧠 Lumina AI")
    st.caption("Your Intelligent AI Companion")

    # NEW CHAT

    if st.button(
        "➕ New Chat",
        use_container_width=True
    ):

        chat_id = str(uuid.uuid4())

        st.session_state.chats[chat_id] = {
            "title": "New Chat",
            "messages": [
                SystemMessage(
                    content="You are Lumina AI."
                )
            ]
        }

        st.session_state.current_chat = chat_id

        st.rerun()

    st.divider()

    # SEARCH

    search = st.text_input(
        "🔍 Search Chats",
        placeholder="Search..."
    )

    st.markdown("### 💬 Chats")

    # CHAT HISTORY

    for chat_id, chat_data in reversed(
        list(st.session_state.chats.items())
    ):

        title = chat_data["title"]

        if title == "New Chat":
            continue

        if search:

            if search.lower() not in title.lower():
                continue

        if st.button(
            title,
            key=chat_id,
            use_container_width=True
        ):

            st.session_state.current_chat = chat_id
            st.rerun()

    st.divider()

    # SETTINGS

    with st.expander(
        "⚙️ Settings",
        expanded=False
    ):

        model_name = st.selectbox(
            "Model",
            [
                "llama-3.3-70b-versatile",
                "llama3-70b-8192",
                "llama3-8b-8192"
            ]
        )

        temperature = st.slider(
            "Temperature",
            0.0,
            1.5,
            0.7,
            0.1
        )

        theme = st.selectbox(
            "Theme",
            [
                "Dark",
                "Light"
            ]
        )

        if theme != st.session_state.theme:

            st.session_state.theme = theme
            st.rerun()

    st.divider()

    # ACCOUNT

    with st.expander(
        "👤 Account",
        expanded=False
    ):

        st.markdown(
            """
            **Name:** Akash

            **Assistant:** Lumina AI

            **Plan:** Free
            """
        )

# -----------------------
# MODEL
# -----------------------

llm = ChatGroq(
    model=model_name,
    temperature=temperature
)

# -----------------------
# CURRENT CHAT
# -----------------------

current_chat = st.session_state.chats[
    st.session_state.current_chat
]

messages = current_chat["messages"]


# -----------------------
# HEADER
# -----------------------

st.markdown(
    """
    <div class="main-title">
        🧠 Lumina AI
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="chat-subtitle">
        Your Intelligent AI Companion
    </div>
    """,
    unsafe_allow_html=True
)

if len(messages) == 1:

    st.markdown(
        """
        # 👋 Welcome to Lumina AI

        ### What can I help you with today?

        - 💻 Programming
        - 🤖 AI & Machine Learning
        - 📚 DSA & Competitive Programming
        - 📄 Resume Building
        - 🎯 Interview Preparation
        - 🌎 General Knowledge
        """
    )

# -----------------------
# DISPLAY MESSAGES
# -----------------------

for msg in messages:

    if isinstance(msg, HumanMessage):

        with st.chat_message(
            "user",
            avatar="👤"
        ):
            st.markdown(msg.content)

    elif isinstance(msg, AIMessage):

        with st.chat_message(
            "assistant",
            avatar="🧠"
        ):
            st.markdown(msg.content)

# -----------------------
# CHAT INPUT
# -----------------------

prompt = st.chat_input(
    "Message Lumina AI..."
)

if prompt:

    with st.chat_message(
        "user",
        avatar="👤"
    ):
        st.markdown(prompt)

    messages.append(
        HumanMessage(content=prompt)
    )

    # Generate title from first user message

    if current_chat["title"] == "New Chat":

        title = " ".join(
             prompt.split()[:4]
        )

        if len(title) < 3:
            title = "New Conversation"

        current_chat["title"] = title

    with st.chat_message(
        "assistant",
        avatar="🧠"
    ):

        placeholder = st.empty()

        full_response = ""

        try:

            for chunk in llm.stream(messages):

                if chunk.content:

                    full_response += chunk.content

                    placeholder.markdown(
                        full_response + "▌"
                    )

            placeholder.markdown(full_response)

            messages.append(
                AIMessage(
                    content=full_response
                )
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )