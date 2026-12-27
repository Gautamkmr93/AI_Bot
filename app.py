# # # import streamlit as st
# # # from ai.conversation_memory import ConversationMemory
# # # from ai.llm_client import UnifiedLLMClient
# # # from config.settings import DEFAULT_SAMPLE_CSV, LLM_PROVIDER
# # # from core.data_loader import load_csv
# # # from core.data_processor import process_dataframe
# # # from core.data_validator import validate_dataframe
# # # from ui.chat_interface import render_chat_interface

# # # st.set_page_config(
# # #     page_title="Meter Health Intelligence Assistant",
# # #     page_icon="⚡",
# # #     layout="wide",
# # # )

# # # # Initialize session state
# # # if "memory" not in st.session_state:
# # #     st.session_state["memory"] = ConversationMemory()
# # # if "llm_provider" not in st.session_state:
# # #     st.session_state["llm_provider"] = LLM_PROVIDER

# # # # Sidebar
# # # with st.sidebar:
# # #     st.header("Configuration")
# # #     provider = st.selectbox(
# # #         "LLM Provider",
# # #         options=["ollama", "gemini"],
# # #         index=0 if st.session_state["llm_provider"] == "ollama" else 1,
# # #         help="Use 'ollama' for free local open-source models (Qwen 2.5) or 'gemini' for cloud API.",
# # #     )
# # #     st.session_state["llm_provider"] = provider
# # #     llm_client = UnifiedLLMClient(provider=provider)
# # #     ok, status_msg = llm_client.check_status()
# # #     if ok:
# # #         st.success(f"● {status_msg}")
# # #     else:
# # #         st.warning(f"● {status_msg}")

# # #     st.divider()
# # #     if st.button("Clear Conversation", use_container_width=True):
# # #         st.session_state["memory"].clear()
# # #         st.session_state.pop("executive_briefing", None)
# # #         st.rerun()

# # # # Load & validate default CSV
# # # try:
# # #     raw_df = load_csv(DEFAULT_SAMPLE_CSV)
# # #     is_valid, errors, warnings = validate_dataframe(raw_df)
# # #     for w in warnings:
# # #         st.warning(w)
# # #     if not is_valid:
# # #         for e in errors:
# # #             st.error(e)
# # #         st.stop()

# # #     df = process_dataframe(raw_df)

# # # except Exception as exc:
# # #     st.error(f"Application failed to load dataset: {exc}")
# # #     st.stop()

# # # # Main Header & Chat Interface
# # # st.title("⚡ Meter Health Intelligence Assistant")
# # # st.caption("AI-powered Smart Meter Monitoring, Diagnostics & Predictive Insights")

# # # render_chat_interface(df, st.session_state["memory"], llm_client)

# # import streamlit as st
# # from ai.llm_client import UnifiedLLMClient
# # from config.settings import DEFAULT_SAMPLE_CSV, LLM_PROVIDER
# # from core.data_loader import load_csv
# # from core.data_processor import process_dataframe
# # from core.data_validator import validate_dataframe
# # from ui.auth import (
# #     USERS,
# #     create_new_chat,
# #     get_active_memory,
# #     get_runtime_store,
# #     render_login_screen,
# #     update_chat_title_from_first_message,
# # )
# # from ui.chat_interface import render_chat_interface

# # st.set_page_config(
# #     page_title="Meter Health Intelligence Assistant",
# #     page_icon="⚡",
# #     layout="wide",
# # )

# # # 1. Require login before showing the app
# # if not render_login_screen():
# #     st.stop()

# # current_user = st.session_state["authenticated_user"]
# # user_info = USERS[current_user]

# # if "llm_provider" not in st.session_state:
# #     st.session_state["llm_provider"] = LLM_PROVIDER

# # # 2. Load active conversation memory for this user
# # memory = get_active_memory(current_user)
# # active_chat_id = st.session_state["active_chat_id"]
# # update_chat_title_from_first_message(current_user, active_chat_id)

# # # 3. Left Panel: User info, New Chat, Saved Chats, LLM Config, Sign Out
# # with st.sidebar:
# #     st.markdown(f"**{user_info['name']}**")
# #     st.caption(user_info["role"])

# #     if st.button("+ New Chat", use_container_width=True):
# #         create_new_chat(current_user)
# #         st.rerun()

# #     st.divider()
# #     st.caption("Your Conversations")
# #     user_chats = get_runtime_store()[current_user]
# #     # Show newest conversations first
# #     for cid, cdata in reversed(list(user_chats.items())):
# #         label = cdata["title"]
# #         is_active = cid == active_chat_id
# #         btn_label = f"▸ {label}" if is_active else label
# #         if st.button(btn_label, key=f"chat_{cid}", use_container_width=True):
# #             st.session_state["active_chat_id"] = cid
# #             st.rerun()

# #     st.divider()
# #     st.subheader("Configuration")
# #     provider = st.selectbox(
# #         "LLM Provider",
# #         options=["ollama", "gemini"],
# #         index=0 if st.session_state["llm_provider"] == "ollama" else 1,
# #     )
# #     st.session_state["llm_provider"] = provider
# #     llm_client = UnifiedLLMClient(provider=provider)
# #     ok, status_msg = llm_client.check_status()
# #     if ok:
# #         st.success(f"● {status_msg}")
# #     else:
# #         st.warning(f"● {status_msg}")

# #     st.divider()
# #     if st.button("Clear Current Chat", use_container_width=True):
# #         memory.clear()
# #         user_chats[active_chat_id]["title"] = "New Chat"
# #         st.rerun()

# #     if st.button("Sign Out", use_container_width=True):
# #         st.session_state.pop("authenticated_user", None)
# #         st.session_state.pop("active_chat_id", None)
# #         st.rerun()

# # # 4. Load & validate default CSV
# # try:
# #     raw_df = load_csv(DEFAULT_SAMPLE_CSV)
# #     is_valid, errors, warnings = validate_dataframe(raw_df)
# #     for w in warnings:
# #         st.warning(w)
# #     if not is_valid:
# #         for e in errors:
# #             st.error(e)
# #         st.stop()
# #     df = process_dataframe(raw_df)
# # except Exception as exc:
# #     st.error(f"Application failed to load dataset: {exc}")
# #     st.stop()

# # # 5. Main Chat Interface
# # st.title("⚡ Meter Health Intelligence Assistant")
# # st.caption("AI-powered Smart Meter Monitoring, Diagnostics & Predictive Insights")

# # render_chat_interface(df, memory, llm_client)

# import streamlit as st
# from ai.llm_client import UnifiedLLMClient
# from config.settings import DEFAULT_SAMPLE_CSV, LLM_PROVIDER
# from core.data_loader import load_csv
# from core.data_processor import process_dataframe
# from core.data_validator import validate_dataframe
# from ui.auth import (
#     USERS,
#     create_new_chat,
#     get_active_memory,
#     get_runtime_store,
#     render_login_screen,
#     update_chat_title_from_first_message,
# )
# from ui.chat_interface import render_chat_interface

# st.set_page_config(
#     page_title="Meter Health Intelligence Assistant",
#     page_icon="⚡",
#     layout="wide",
# )

# # 1. Require login before showing the app
# if not render_login_screen():
#     st.stop()

# current_user = st.session_state["authenticated_user"]
# user_info = USERS[current_user]

# if "llm_provider" not in st.session_state:
#     st.session_state["llm_provider"] = LLM_PROVIDER

# # 2. Load active conversation memory for this user
# memory = get_active_memory(current_user)
# active_chat_id = st.session_state["active_chat_id"]
# update_chat_title_from_first_message(current_user, active_chat_id)

# # 3. Left Panel: Configuration on top, then User info, New Chat, Saved Chats, Clear & Sign Out
# with st.sidebar:
#     st.subheader("Configuration")
#     provider = st.selectbox(
#         "LLM Provider",
#         options=["ollama", "gemini"],
#         index=0 if st.session_state["llm_provider"] == "ollama" else 1,
#     )
#     st.session_state["llm_provider"] = provider
#     llm_client = UnifiedLLMClient(provider=provider)
#     ok, status_msg = llm_client.check_status()
#     if ok:
#         st.success(f"● {status_msg}")
#     else:
#         st.warning(f"● {status_msg}")

#     st.divider()
#     st.markdown(f"**{user_info['name']}**")
#     st.caption(user_info["role"])

#     if st.button("+ New Chat", use_container_width=True):
#         create_new_chat(current_user)
#         st.rerun()

#     st.caption("Your Conversations")
#     user_chats = get_runtime_store()[current_user]
#     # Show newest conversations first
#     for cid, cdata in reversed(list(user_chats.items())):
#         label = cdata["title"]
#         is_active = cid == active_chat_id
#         btn_label = f"▸ {label}" if is_active else label
#         if st.button(btn_label, key=f"chat_{cid}", use_container_width=True):
#             st.session_state["active_chat_id"] = cid
#             st.rerun()

#     st.divider()
#     if st.button("Clear Current Chat", use_container_width=True):
#         memory.clear()
#         user_chats[active_chat_id]["title"] = "New Chat"
#         st.rerun()

#     if st.button("Sign Out", use_container_width=True):
#         st.session_state.pop("authenticated_user", None)
#         st.session_state.pop("active_chat_id", None)
#         st.rerun()

# # 4. Load & validate default CSV
# try:
#     raw_df = load_csv(DEFAULT_SAMPLE_CSV)
#     is_valid, errors, warnings = validate_dataframe(raw_df)
#     for w in warnings:
#         st.warning(w)
#     if not is_valid:
#         for e in errors:
#             st.error(e)
#         st.stop()
#     df = process_dataframe(raw_df)
# except Exception as exc:
#     st.error(f"Application failed to load dataset: {exc}")
#     st.stop()

# # 5. Main Chat Interface
# st.title("⚡ Meter Health Intelligence Assistant")
# st.caption("AI-powered Smart Meter Monitoring, Diagnostics & Predictive Insights")

# render_chat_interface(df, memory, llm_client)

import streamlit as st
from ai.llm_client import UnifiedLLMClient
from config.settings import DEFAULT_SAMPLE_CSV, LLM_PROVIDER
from core.data_loader import load_csv
from core.data_processor import process_dataframe
from core.data_validator import validate_dataframe
from ui.auth import (
    USERS,
    get_active_memory,
    get_runtime_store,
    render_login_screen,
    save_user_chat_to_csv,
    update_chat_title_from_first_message,
)
from ui.chat_interface import render_chat_interface

st.set_page_config(
    page_title="Meter Health AI",
    page_icon="",
    layout="wide",
)

# 1. Require login
if not render_login_screen():
    st.stop()

current_user = st.session_state["authenticated_user"]
user_info = USERS[current_user]

if "llm_provider" not in st.session_state:
    st.session_state["llm_provider"] = LLM_PROVIDER

# 2. Load active conversation from CSV-backed store
memory = get_active_memory(current_user)
active_chat_id = st.session_state["active_chat_id"]
user_chats = get_runtime_store()[current_user]
update_chat_title_from_first_message(current_user, active_chat_id)

# Save current chat to CSV whenever messages exist
if memory.messages:
    save_user_chat_to_csv(
        username=current_user,
        chat_id=active_chat_id,
        title=user_chats[active_chat_id]["title"],
        memory=memory,
    )

# 3. Left Panel: Configuration on top, then User info & Your Conversations
with st.sidebar:
    st.subheader("Configuration")
    provider = st.selectbox(
        "LLM Provider",
        options=["ollama", "gemini"],
        index=0 if st.session_state["llm_provider"] == "ollama" else 1,
    )
    st.session_state["llm_provider"] = provider
    llm_client = UnifiedLLMClient(provider=provider)
    ok, status_msg = llm_client.check_status()
    if ok:
        st.success(f"● {status_msg}")
    else:
        st.warning(f"● {status_msg}")

    st.divider()
    st.markdown(f"**{user_info['name']}**")
    st.caption(user_info["role"])

    st.caption("Your Conversations")
    for cid, cdata in reversed(list(user_chats.items())):
        label = cdata["title"]
        is_active = cid == active_chat_id
        btn_label = f"▸ {label}" if is_active else label
        if st.button(btn_label, key=f"chat_{cid}", use_container_width=True):
            st.session_state["active_chat_id"] = cid
            st.rerun()

    st.divider()
    if st.button("Clear Current Chat", use_container_width=True):
        memory.clear()
        user_chats[active_chat_id]["title"] = "New Chat"
        save_user_chat_to_csv(
            username=current_user,
            chat_id=active_chat_id,
            title="New Chat",
            memory=memory,
        )
        st.rerun()

    if st.button("Sign Out", use_container_width=True):
        st.session_state.pop("authenticated_user", None)
        st.session_state.pop("active_chat_id", None)
        st.rerun()

# 4. Load & validate default CSV
try:
    raw_df = load_csv(DEFAULT_SAMPLE_CSV)
    is_valid, errors, warnings = validate_dataframe(raw_df)
    for w in warnings:
        st.warning(w)
    if not is_valid:
        for e in errors:
            st.error(e)
        st.stop()
    df = process_dataframe(raw_df)
except Exception as exc:
    st.error(f"Application failed to load dataset: {exc}")
    st.stop()

# 5. Main Chat Interface
st.title("Meter Health AI")
# st.caption("Smart Meter Monitoring & Diagnostics")
render_chat_interface(df, memory, llm_client)