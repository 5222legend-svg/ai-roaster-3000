```python
import streamlit as st
import os
from groq import Groq
from PIL import Image
import io
import base64

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="ROAST MASTER 3000", page_icon="💀", layout="centered")

# ------------------ CUSTOM CSS ------------------
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; font-family: 'Comic Sans MS', cursive, sans-serif; }
    h1, h2 { color: #FF4B4B !important; text-transform: uppercase; text-shadow: 2px 2px #ffffff; }
    .roast-container {
        background-color: #262730;
        border: 5px solid #FF4B4B;
        padding: 25px;
        border-radius: 15px;
        color: #ffffff;
        font-size: 24px;
        font-weight: bold;
        text-align: center;
        box-shadow: 10px 10px 0px #FF4B4B;
    }
    div.stButton > button {
        background-color: #FF4B4B;
        color: white;
        border-radius: 50px;
        width: 100%;
        height: 3.5em;
        font-size: 22px;
        font-weight: bold;
        border: 3px solid white;
    }
    </style>
""", unsafe_allow_html=True)

st.title("💀 ROAST MASTER 3000")

# ------------------ LOAD API KEY ------------------
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("⚠️ API key not found. Please set GROQ_API_KEY in Streamlit Secrets.")
    st.stop()

# Initialize Groq client
client = Groq(api_key=api_key)

# ------------------ IMAGE ENCODING ------------------
def encode_image(image):
    if image.mode != "RGB":
        image = image.convert("RGB")

    buffered = io.BytesIO()
    image.save(buffered, format="JPEG")
    return base64.b64encode(buffered.getvalue()).decode('utf-8')

# ------------------ FILE UPLOAD ------------------
uploaded_file = st.file_uploader("UPLOAD A VICTIM", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="TARGET IDENTIFIED.", use_container_width=True)

    if st.button("EXECUTE SAVAGE ROAST"):
        with st.spinner("Analyzing your life choices..."):
            try:
                base64_image = encode_image(image)

                response = client.chat.completions.create(
                    model="meta-llama/llama-4-scout-17b-16e-instruct",
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {
                                    "type": "text",
                                    "text": "You are a savage roast comedian. Roast the person in this image brutally but humorously. Do NOT describe the image. Focus on creative, funny insults."
                                },
                                {
                                    "type": "image_url",
                                    "image_url": {
                                        "url": f"data:image/jpeg;base64,{base64_image}"
                                    },
                                },
                            ],
                        }
                    ],
                )

                roast_result = response.choices[0].message.content

                st.markdown(
                    f'<div class="roast-container">{roast_result}</div>',
                    unsafe_allow_html=True
                )

                st.balloons()

            except Exception as e:
                st.error(f"SYSTEM FAILURE: {e}")
