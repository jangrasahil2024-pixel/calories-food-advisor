import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(page_title="Gemini Health App")
st.header("Gemini Health App")

uploaded_file = st.file_uploader(
    "Choose an image...", type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

submit = st.button("Tell me total calories")

input_prompt = """
You are an expert Nutritionist.

Analyze the uploaded food image.

Return:

1. Food items detected.
2. Estimated calories for each item.
3. Total calories.
4. Protein, Carbohydrates and Fat.
5. Tell whether the meal is healthy or unhealthy.
"""

if submit:
    if uploaded_file is None:
        st.warning("Please upload an image.")
    else:
        image_bytes = uploaded_file.getvalue()

        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type=uploaded_file.type,
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                input_prompt,
                image_part,
            ],
        )

        st.subheader("Response")
        st.write(response.text)