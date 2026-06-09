import streamlit as st

st.set_page_config(
    page_title="✨ MBTI 진로 탐험관",
    page_icon="🚀",
    layout="wide"
)

# -----------------------------
# CSS
# -----------------------------
st.markdown("""
<style>

.main {
    background: linear-gradient(135deg,#6a11cb,#2575fc);
}

.block-container {
    padding-top: 2rem;
}

.big-title {
    text-align:center;
    font-size:60px;
    font-weight:900;
    color:white;
    margin-bottom:10px;
    text-shadow:3px 3px 10px rgba(0,0,0,0.3);
}

.subtitle {
    text-align:center;
    font-size:22px;
    color:#f5f5f5;
    margin-bottom:40px;
}

.card {
    background:white;
    border-radius:25px;
    padding:25px;
    margin-top:20px;
    box-shadow:0px 8px 25px rgba(0,0,0,0.15);
}

.job-card {
    background:linear-gradient(135deg,#ffecd2,#fcb69f);
    border-radius:20px;
    padding:18px;
    margin:10px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
    box-shadow:0px 4px 12px rgba(0,0,0,0.15);
}

.strength-card {
    background:linear-gradient(135deg,#84fab0,#8fd3f4);
    border-radius:18px;
    padding:15px;
    margin-top:10px;
    font-size:18px;
}

.footer {
    text-align:center;
    color:white;
    font-size:18px;
    margin-top:40px;
}

.badge {
    background:linear-gradient(135deg,#ff9a9e,#fad0c4);
    padding:10px 25px;
    border-radius:50px;
    font-size:30px;
    font-weight:bold;
    display:inline-block;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# 데이터
# -----------------------------
mbti_jobs = {
    "INTJ": {
        "strength": "🧠 전략적 사고와 문제 해결 능력이 뛰어나요.",
        "jobs": ["👨‍💻 소프트웨어 개발자", "📊 데이터 과학자", "🔬 연구원", "🏗️ 시스템 설계자"]
    },
    "INTP": {
        "strength": "💡 창의적 아이디어와 논리적 분석을 잘해요.",
        "jobs": ["🤖 AI 엔지니어", "🔍 연구원", "📈 데이터 분석가", "💻 프로그래머"]
    },
    "ENTJ": {
        "strength": "👑 리더십과 추진력이 강해요.",
        "jobs": ["🏢 CEO", "📋 경영 컨설턴트", "💰 투자 전문가", "🚀 프로젝트 매니저"]
    },
    "ENTP": {
        "strength": "⚡ 혁신적이고 도전을 즐겨요.",
        "jobs": ["🚀 스타트업 창업가", "📢 마케터", "🎤 방송인", "💼 사업 개발자"]
    },
    "INFJ": {
        "strength": "💖 공감 능력과 통찰력이 뛰어나요.",
        "jobs": ["🧑‍🏫 교사", "🧠 상담사", "✍️ 작가", "🌍 사회운동가"]
    },
    "INFP": {
        "strength": "🎨 창의성과 이상주의 성향이 강해요.",
        "jobs": ["🎨 디자이너", "✍️ 작가", "🎬 영화감독", "🎵 음악가"]
    },
    "ENFJ": {
        "strength": "🌟 사람들을 이끄는 능력이 뛰어나요.",
        "jobs": ["👨‍🏫 교육자", "🎤 강연가", "🤝 인사담당자", "🏥 상담사"]
    },
    "ENFP": {
        "strength": "🎉 에너지가 넘치고 창의적이에요.",
        "jobs": ["📢 광고기획자", "🎭 배우", "📱 콘텐츠 크리에이터", "🎤 MC"]
    },
    "ISTJ": {
        "strength": "📚 책임감과 성실함이 뛰어나요.",
        "jobs": ["⚖️ 공무원", "📑 회계사", "🏦 은행원", "🧾 세무사"]
    },
    "ISFJ": {
        "strength": "🤗 배려심이 깊고 꼼꼼해요.",
        "jobs": ["🏥 간호사", "🧑‍🏫 교사", "💊 약사", "👩‍💼 행정직"]
    },
    "ESTJ": {
        "strength": "📈 조직 관리 능력이 뛰어나요.",
        "jobs": ["🏢 관리자", "👮 경찰 간부", "⚖️ 행정가", "📋 운영 책임자"]
    },
    "ESFJ": {
        "strength": "😊 친화력이 뛰어나고 협력을 잘해요.",
        "jobs": ["🏨 호텔리어", "👩‍🏫 교사", "🤝 HR 담당자", "🛍️ 서비스 매니저"]
    },
    "ISTP": {
        "strength": "🔧 실용적 문제 해결 능력이 뛰어나요.",
        "jobs": ["✈️ 항공 정비사", "🚗 자동차 엔지니어", "🔌 기술자", "🛠️ 기계 설계자"]
    },
    "ISFP": {
        "strength": "🎨 감각적이고 예술성이 뛰어나요.",
        "jobs": ["📷 사진작가", "🎨 디자이너", "🎬 영상 제작자", "🎭 예술가"]
    },
    "ESTP": {
        "strength": "⚡ 행동력이 뛰어나고 도전을 즐겨요.",
        "jobs": ["💼 영업 전문가", "🏅 스포츠 선수", "📢 행사 기획자", "🚓 경찰관"]
    },
    "ESFP": {
        "strength": "🌈 활발하고 사람들과 함께하는 것을 좋아해요.",
        "jobs": ["🎤 연예인", "📱 인플루언서", "🎭 공연 예술가", "🏨 관광 가이드"]
    }
}

# -----------------------------
# 제목
# -----------------------------
st.markdown(
    "<div class='big-title'>🚀 MBTI 진로 탐험관 ✨</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>🌈 나의 MBTI로 어울리는 직업을 찾아보세요! 💼</div>",
    unsafe_allow_html=True
)

# -----------------------------
# 선택 영역
# -----------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

mbti = st.selectbox(
    "🎯 MBTI를 선택하세요",
    sorted(mbti_jobs.keys())
)

st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# 결과
# -----------------------------
if mbti:

    info = mbti_jobs[mbti]

    st.markdown(
        f"""
        <div style='text-align:center;margin-top:20px;'>
            <span class='badge'>🎉 {mbti} 🎉</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown(
            f"""
            <div class='strength-card'>
            <h3>⭐ MBTI 강점</h3>
            <p>{info["strength"]}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div class='card'>
            <h2 style='text-align:center;'>💼 추천 직업</h2>
            """,
            unsafe_allow_html=True
        )

        c1, c2 = st.columns(2)

        for i, job in enumerate(info["jobs"]):

            if i % 2 == 0:
                with c1:
                    st.markdown(
                        f"<div class='job-card'>{job}</div>",
                        unsafe_allow_html=True
                    )
            else:
                with c2:
                    st.markdown(
                        f"<div class='job-card'>{job}</div>",
                        unsafe_allow_html=True
                    )

        st.markdown("</div>", unsafe_allow_html=True)

    st.balloons()

# -----------------------------
# 하단
# -----------------------------
st.markdown(
    """
    <div class='footer'>
    🌟 MBTI는 참고 자료일 뿐이며,<br>
    자신의 흥미와 적성을 함께 고려하는 것이 중요합니다! 🚀
    </div>
    """,
    unsafe_allow_html=True
)
