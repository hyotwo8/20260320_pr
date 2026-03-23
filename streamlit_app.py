import streamlit as st

# 페이지 제목
st.title("👋 대학생 자기소개 페이지")

# 이름과 기본 정보
st.header("안녕하세요!")
st.subheader("제 이름은 [고효원]입니다.")
st.write("**학년:** [2학년]")
st.write("**전공:** [수학교육과]")
st.write("**학교:** [인천대학교]")

# 사진 업로드 또는 표시 (선택적)
# st.image("path/to/your/photo.jpg", caption="프로필 사진", width=200)

# 자기소개 텍스트
st.header("자기소개")
st.write("""
안녕하세요! 저는 [인천대학교] [수학교육과] [2학년] 학생입니다.

프로그래밍과 데이터 분석에 관심이 많아요. 특히 [Python]과 [웹 개발]을 공부하고 있어요.
[동아리 활동이나 아르바이트 경험]을 통해 [팀워크나 리더십]을 기르고 있습니다.

졸업 후에는 [소프트웨어 엔지니어]로 일하면서 [AI나 빅데이터 분야]에서 일하고 싶어요.
""")

# 관심 분야 및 취미
st.header("관심 분야 및 취미")
interests = [
    "프로그래밍",
    "데이터 분석",
    "웹 개발",
    "독서",
    "여행",
    # 여기에 더 추가하세요
]
st.write("**관심 분야:**")
for interest in interests[:3]:  # 관심 분야
    st.write(f"- {interest}")
st.write("**취미:**")
for hobby in interests[3:]:  # 취미
    st.write(f"- {hobby}")

# 기술 스킬 섹션
st.header("기술 스킬")
skills = [
    "Python",
    "Java",
    "HTML/CSS",
    "JavaScript",
    "SQL",
    # 여기에 더 추가하세요
]
for skill in skills:
    st.write(f"- {skill}")

# 연락처 정보
st.header("연락처")
st.write("이메일: [your.email@example.com]")
st.write("GitHub: [https://github.com/yourusername]")
st.write("LinkedIn: [https://linkedin.com/in/yourprofile]")

# 프로젝트 또는 경험
st.header("프로젝트 및 경험")
st.write("**학교 프로젝트:** [예: 캡스톤 디자인 프로젝트 - 스마트 앱 개발]")
st.write("**개인 프로젝트:** [예: 개인 블로그 만들기]")
st.write("**인턴십/아르바이트:** [예: IT 회사 인턴 경험]")

# 목표
st.header("미래 목표")
st.write("졸업 후 [소프트웨어 개발자]로 취업하여 [혁신적인 기술]을 개발하고 싶습니다. 또한 [해외 유학]이나 [창업]에도 관심이 있어요.")

# 푸터
st.write("---")
st.write("이 페이지는 Streamlit으로 만들어졌습니다.")
