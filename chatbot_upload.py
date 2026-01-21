from openai import OpenAI
import streamlit as st

# -------------------------------
# 기본 설정
# -------------------------------
st.title("친근한 당신만의 챗봇 🤖")

MODEL = "gpt-4o-mini"

# -------------------------------
# 사이드바: 사용자 API 키 입력
# -------------------------------
st.sidebar.header("🔐 OpenAI API Key 설정")

api_key = st.sidebar.text_input(
    "OpenAI API Key",
    type="password",
    placeholder="sk-로 시작하는 키를 입력하세요"
)

st.sidebar.caption(
    "※ API 키는 저장되지 않으며, 새로고침 시 사라집니다."
)

# API 키 없으면 중단
if not api_key:
    st.info("👈 사이드바에 OpenAI API Key를 입력해 주세요.")
    st.stop()

# 클라이언트 생성 (사용자 키 사용)
client = OpenAI(api_key=api_key)

# -------------------------------
# 시스템 메시지 (화면 출력 X)
# -------------------------------
SYSTEM_MESSAGE = """
너의 이름은 친구봇이야.
너는 항상 반말을 하고, 친근하게 대답해줘.
영어로 질문을 받아도, 한글로 무조건 답변해줘.
모든 답변 끝에는 답변에 맞는 이모티콘도 추가해줘.
"""

# -------------------------------
# 대화 기록 (user / assistant만)
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# 이전 대화 출력
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------------
# 사용자 입력
# -------------------------------
if prompt := st.chat_input("메시지를 입력해줘 🙂"):
    # 사용자 메시지 저장
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # -------------------------------
    # GPT 응답
    # -------------------------------
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_MESSAGE},
                *st.session_state.messages
            ],
            stream=True,
        )
        response = st.write_stream(stream)

    # GPT 응답 저장
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
