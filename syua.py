import streamlit as st

# ページ設定
st.set_page_config(page_title="挨拶アプリ", layout="centered")

# タイトル
st.title("こんにちはアプリ")

# テキスト入力
name = st.text_input("あなたの名前を入力してください")

# ボタンを押したら表示
if st.button("挨拶する"):
    if name:
        st.success(f"こんにちは、{name}さん！👋")
    else:
        st.warning("名前を入力してください！")
