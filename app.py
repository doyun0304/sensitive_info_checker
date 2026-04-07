import streamlit as st
import re

PATTERNS = {
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "Google API Key": r"AIza[0-9A-Za-z\\-_]{35}",
    "Generic Secret": r"(?i)(api_key|secret|password|token|auth)[\s:='\"]+[0-9a-zA-Z]{16,}"
}

st.title("My Code Safety Checker")
st.write("커밋 전, 민감한 정보가 포함되어 있는지 1초 만에 확인하세요.")

code_input = st.text_area("여기에 코드를 붙여넣으세요:", height=300)

if st.button("검사하기"):
    if code_input:
        found_any = False
        highlighted_code = code_input
        
        for name, pattern in PATTERNS.items():
            matches = re.findall(pattern, code_input)
            if matches:
                found_any = True
                st.warning(f"!!! {len(matches)}개의 {name} 위험이 탐지되었습니다 !!!")
                for match in matches:
                    highlighted_code = highlighted_code.replace(match, f"🚩【{match}】🚩")

        if not found_any:
            st.success("탐지된 민감 정보가 없습니다. 안심하고 커밋하세요!")
        else:
            st.code(highlighted_code)
            if st.button("도움이 되었나요? (피드백 데이터 수집)"):
                st.write("감사합니다!")
    else:
        st.info("코드를 먼저 입력해주세요.")