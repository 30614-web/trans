import streamlit as st
from googletrans import Translator
from gtts import gTTS
import io

# 웹 페이지 기본 설정
st.set_page_config(page_title="다국어 번역기", page_icon="🌐", layout="centered")

st.title("🌐 다국어 번역 및 발음 듣기")
st.write("한국어를 입력하면 번역은 물론, **발음 기호**와 **원어민 음성(듣기)**까지 제공합니다.")

# 사용자 입력창
text_to_translate = st.text_area("번역할 한국어 텍스트를 입력하세요:", height=150, placeholder="여기에 텍스트를 입력하세요...")

# 대상 언어 코드 딕셔너리
target_languages = {
    "🇺🇸 영어 (English)": "en",
    "🇯🇵 일본어 (日本語)": "ja",
    "🇨🇳 중국어 (简体中文)": "zh-cn",
    "🇫🇷 프랑스어 (Français)": "fr"
}

# 번역 버튼
if st.button("번역 및 발음 생성", type="primary", use_container_width=True):
    if text_to_translate.strip():
        st.divider()
        st.subheader("✨ 번역 및 발음 결과")
        
        translator = Translator()
        
        # 2열로 나누어서 결과를 깔끔하게 보여줌
        col1, col2 = st.columns(2)
        columns = [col1, col2, col1, col2] 
        
        for i, (lang_name, lang_code) in enumerate(target_languages.items()):
            with columns[i]:
                st.markdown(f"**{lang_name}**")
                try:
                    # 1. 번역 및 발음 기호 가져오기
                    result = translator.translate(text_to_translate, src='ko', dest=lang_code)
                    translated_text = result.text
                    pronunciation = result.pronunciation
                    
                    # 텍스트 출력
                    st.success(translated_text)
                    
                    # 2. 발음 기호 출력 (발음 기호가 제공되는 언어만 출력)
                    if pronunciation and str(pronunciation).strip().lower() != translated_text.strip().lower():
                        st.caption(f"🗣️ **발음:** {pronunciation}")
                    
                    # 3. 음성 파일 생성 (gTTS)
                    tts = gTTS(text=translated_text, lang=lang_code)
                    sound_file = io.BytesIO()
                    tts.write_to_fp(sound_file)
                    
                    # 오디오 플레이어 출력
                    st.audio(sound_file, format='audio/mp3')
                    
                except Exception as e:
                    st.error(f"오류가 발생했습니다: {e}")
    else:
        st.warning("번역할 텍스트를 먼저 입력해주세요.")
