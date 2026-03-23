import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.font_manager as fm

# 한글 폰트 설정
font_path = 'fonts/NanumGothic-Bold.ttf'
fm.fontManager.addfont(font_path)
font_name = fm.FontProperties(fname=font_path).get_name()
plt.rcParams['font.family'] = font_name

st.title("데이터 시각화 페이지")

st.write("이 페이지에서는 샘플 데이터를 사용하여 다양한 그래프를 표시합니다.")

# 샘플 데이터 생성
data = {
    '카테고리': ['A', 'B', 'C', 'D', 'E'],
    '값': [10, 20, 15, 25, 30]
}
df = pd.DataFrame(data)

st.subheader("바 차트")
fig, ax = plt.subplots()
ax.bar(df['카테고리'], df['값'])
ax.set_xlabel('카테고리')
ax.set_ylabel('값')
ax.set_title('샘플 바 차트')
st.pyplot(fig)

st.subheader("라인 차트")
fig2, ax2 = plt.subplots()
ax2.plot(df['카테고리'], df['값'], marker='o')
ax2.set_xlabel('카테고리')
ax2.set_ylabel('값')
ax2.set_title('샘플 라인 차트')
st.pyplot(fig2)

st.subheader("데이터 테이블")
st.dataframe(df)
