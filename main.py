import streamlit as st

st.set_page_config(
    page_title="MBTI 포켓몬 추천",
    page_icon="⚡",
    layout="centered"
)

pokemon = {
    "INTJ": {
        "name": "뮤츠",
        "emoji": "🧬",
        "desc": "전략적이고 독립적인 사고를 하는 최고의 지략가.",
        "reason": "강한 지성과 냉철한 판단력으로 목표를 달성합니다."
    },
    "INTP": {
        "name": "후딘",
        "emoji": "🧠",
        "desc": "호기심이 많고 분석을 즐기는 천재형.",
        "reason": "지식 탐구와 논리를 좋아하는 모습이 닮았습니다."
    },
    "ENTJ": {
        "name": "리자몽",
        "emoji": "🔥",
        "desc": "카리스마와 리더십을 가진 강력한 존재.",
        "reason": "목표를 향해 앞장서는 추진력이 뛰어납니다."
    },
    "ENTP": {
        "name": "팬텀",
        "emoji": "👻",
        "desc": "창의적이고 장난기 많은 혁신가.",
        "reason": "새로운 아이디어와 유연한 사고를 즐깁니다."
    },
    "INFJ": {
        "name": "루기아",
        "emoji": "🌊",
        "desc": "평화를 추구하는 신비로운 수호자.",
        "reason": "깊은 통찰력과 배려심이 뛰어납니다."
    },
    "INFP": {
        "name": "이브이",
        "emoji": "🌟",
        "desc": "무한한 가능성을 가진 이상주의자.",
        "reason": "다양한 잠재력과 따뜻한 감성을 지녔습니다."
    },
    "ENFJ": {
        "name": "가디안",
        "emoji": "💚",
        "desc": "타인을 위해 헌신하는 보호자.",
        "reason": "배려심과 공감 능력이 뛰어납니다."
    },
    "ENFP": {
        "name": "피카츄",
        "emoji": "⚡",
        "desc": "밝고 긍정적인 분위기 메이커.",
        "reason": "주변 사람들에게 활력을 주는 존재입니다."
    },
    "ISTJ": {
        "name": "거북왕",
        "emoji": "🐢",
        "desc": "신뢰할 수 있는 든든한 관리자.",
        "reason": "책임감과 성실함이 매우 뛰어납니다."
    },
    "ISFJ": {
        "name": "해피너스",
        "emoji": "🥚",
        "desc": "따뜻한 마음으로 모두를 돌보는 치유사.",
        "reason": "헌신적이고 배려심이 깊습니다."
    },
    "ESTJ": {
        "name": "괴력몬",
        "emoji": "💪",
        "desc": "강한 책임감으로 조직을 이끄는 리더.",
        "reason": "실행력이 뛰어나며 규칙을 중요하게 생각합니다."
    },
    "ESFJ": {
        "name": "윈디",
        "emoji": "🐕",
        "desc": "믿음직하고 모두에게 사랑받는 존재.",
        "reason": "사람들과의 관계를 중요하게 생각합니다."
    },
    "ISTP": {
        "name": "핫삼",
        "emoji": "⚔️",
        "desc": "실용적이며 문제 해결 능력이 뛰어난 장인.",
        "reason": "침착하게 상황을 분석하고 행동합니다."
    },
    "ISFP": {
        "name": "나인테일",
        "emoji": "🦊",
        "desc": "감성이 풍부한 예술가.",
        "reason": "아름다움과 조화를 중요하게 생각합니다."
    },
    "ESTP": {
        "name": "루카리오",
        "emoji": "🥊",
        "desc": "도전 정신이 강한 행동파.",
        "reason": "순간적인 판단과 실행력이 뛰어납니다."
    },
    "ESFP": {
        "name": "푸린",
        "emoji": "🎤",
        "desc": "즐거움을 전하는 엔터테이너.",
        "reason": "사람들과 함께하는 시간을 가장 좋아합니다."
    }
}

st.title("⚡ MBTI 포켓몬 추천")

st.write("당신의 MBTI를 선택하면 가장 잘 어울리는 포켓몬을 추천해드립니다!")

mbti = st.selectbox(
    "MBTI 선택",
    list(pokemon.keys())
)

if st.button("추천받기"):
    p = pokemon[mbti]

    st.markdown("---")

    st.markdown(
        f"""
        <div style="
            border-radius:15px;
            padding:25px;
            background-color:#F5F5F5;
            border:2px solid #FFD54F;
        ">
            <h1 style="text-align:center;">
                {p['emoji']} {p['name']}
            </h1>

            <h3 style="text-align:center;">
                당신의 MBTI는 <span style="color:#1976D2;">{mbti}</span>
            </h3>

            <br>

            <b>✨ 성격</b><br>
            {p['desc']}

            <br><br>

            <b>⭐ 추천 이유</b><br>
            {p['reason']}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.success(f"{mbti}에게 가장 잘 어울리는 포켓몬은 '{p['name']}' 입니다!")

st.markdown("---")
st.caption("Made with Streamlit")
