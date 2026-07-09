import streamlit as st
from deep_translator import GoogleTranslator

# 웹 페이지 기본 설정
st.set_page_config(page_title="다국어 번역기", page_icon="🌐", layout="centered")

st.title("🌐 한국어 다국어 번역기")
st.write("한국어를 입력하면 영어, 일본어, 중국어(간체), 프랑스어로 동시에 번역해 줍니다.")

# 사용자 입력창
text_to_translate = st.text_area("번역할 한국어 텍스트를 입력하세요:", height=150, placeholder="여기에 텍스트를 입력하세요...")

# 대상 언어 코드 딕셔너리
target_languages = {
    "🇺🇸 영어 (English)": "en",
    "🇯🇵 일본어 (日本語)": "ja",
    "🇨🇳 중국어 (简体中文)": "zh-CN",
    "🇫🇷 프랑스어 (Français)": "fr"
}

# 번역 버튼
if st.button("번역하기", type="primary", use_container_width=True):
    if text_to_translate.strip():
        st.divider()
        st.subheader("✨ 번역 결과")
        
        # 2열로 나누어서 결과를 깔끔하게 보여줌
        col1, col2 = st.columns(2)
        columns = [col1, col2, col1, col2] 
        
        for i, (lang_name, lang_code) in enumerate(target_languages.items()):
            try:
                # 번역 수행 (출발어: ko)
                translator = GoogleTranslator(source='ko', target=lang_code)
                translated_text = translator.translate(text_to_translate)
                
                # 결과 출력
                with columns[i]:
                    st.markdown(f"**{lang_name}**")
                    st.info(translated_text)
                    
            except Exception as e:
                with columns[i]:
                    st.error(f"{lang_name} 번역 오류: {e}")
    else:
        st.warning("번역할 텍스트를 먼저 입력해주세요.")
