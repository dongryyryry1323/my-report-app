import streamlit as st
from openai import OpenAI

# AI 연결 설정 (나중에 비밀번호 넣는 곳)
try:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
except:
    st.error("API 키 설정이 필요합니다.")
    st.stop()

st.title("👶 아동발달센터 소견서 자동 생성기")

# 입력 칸 만들기
name = st.text_input("아이 이름")
diagnosis = st.text_input("진단명 (예: 자폐스펙트럼, 발달지연)")
age = st.text_input("현재 연령 (예: 4세 5개월)")
denver = st.text_area("덴버 검사 및 발달 수준 (영역별 특징)")
sensory = st.text_area("감각통합 관련 정보 (촉각 예민성 등)")

# 버튼을 누르면 AI가 글을 씁니다
if st.button("소견서 초안 생성"):
    with st.spinner("전문적인 문장으로 변환 중..."):
        prompt = f"""
        당신은 아동발달센터의 전문 치료사입니다. 아래 정보를 바탕으로 공식 소견서를 작성하세요.
        - 이름: {name}
        - 진단명: {diagnosis}
        - 연령: {age}
        - 발달 수준: {denver}
        - 감각통합 정보: {sensory}
        
        양식: 1. 개요 / 2. 발달 상태 분석 / 3. 감각통합 특성 / 4. 향후 치료 방향
        문체: 부모님이 읽기에 전문적이면서도 따뜻한 느낌으로 작성할 것.
        """
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        
        st.success("작성이 완료되었습니다!")
        st.write(response.choices[0].message.content)
