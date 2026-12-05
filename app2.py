
import streamlit as st
import joblib
import re

st.set_page_config(
page_title="SMS Spam Detection",
page_icon="📩")
st.title("📩 SMS Spam Detection")
st.write("Enter an SMS message to check whether if is Spam or Ham")

@st.cache_resource
def load_files():
    model=joblib.load("spam_model.pk1")
    tfidf=joblib.load("tfidf.pk1")
    return model,tfidf
model,tfidf=load_files()
def clean_text(text):
    text=str(text).lower()
    text = re.sub(r"http\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

EMOJI = {
    "spam": "🚨",
    "ham": "✅"
}

message = st.text_area(
    "Enter your SMS message",
    placeholder="Example: Congratulations! You have won a free prize."
)

if st.button("Check SMS"):
    if message.strip() == "":
        st.warning("Please enter an SMS message first.")
    else:
        vec = tfidf.transform([clean_text(message)])
        prediction = str(model.predict(vec)[0]).lower()

        if prediction == "spam":
            st.error(f"🚨 SPAM MESSAGE: {prediction.upper()}")
        elif prediction == "ham":
            st.success(f"✅ NORMAL MESSAGE: {prediction.upper()}")
        else:
            st.info(f"Prediction: {prediction.upper()}")
