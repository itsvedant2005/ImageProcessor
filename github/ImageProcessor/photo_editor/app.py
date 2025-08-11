import streamlit as st
from PIL import Image, ImageEnhance, ImageOps, ImageFilter
import io

st.set_page_config(page_title="Local Photo Editor", page_icon="🖼", layout="centered")
st.title("🖼 Local Photo Editor")
st.write("Upload an image and type what edits you want. All processing is done locally.")

# Upload
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
edit_instructions = st.text_area("Describe the edits you want", 
                                  placeholder="e.g., increase brightness, make it black & white, sharpen")

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Original", use_column_width=True)

    # Apply edits
    edited_img = image.copy()

    if "brightness" in edit_instructions.lower():
        enhancer = ImageEnhance.Brightness(edited_img)
        edited_img = enhancer.enhance(1.5)

    if "contrast" in edit_instructions.lower():
        enhancer = ImageEnhance.Contrast(edited_img)
        edited_img = enhancer.enhance(1.5)

    if "black" in edit_instructions.lower() or "white" in edit_instructions.lower() or "grayscale" in edit_instructions.lower():
        edited_img = ImageOps.grayscale(edited_img)

    if "sepia" in edit_instructions.lower():
        sepia_img = ImageOps.colorize(ImageOps.grayscale(edited_img), '#704214', '#C0A080')
        edited_img = sepia_img

    if "sharpen" in edit_instructions.lower():
        edited_img = edited_img.filter(ImageFilter.SHARPEN)

    if "color boost" in edit_instructions.lower() or "saturate" in edit_instructions.lower():
        enhancer = ImageEnhance.Color(edited_img)
        edited_img = enhancer.enhance(1.5)

    # Show edited
    st.image(edited_img, caption="Edited", use_column_width=True)

    # Download
    buf = io.BytesIO()
    edited_img.save(buf, format="PNG")
    byte_im = buf.getvalue()

    st.download_button(
        label="Download Edited Image",
        data=byte_im,
        file_name="edited_image.png",
        mime="image/png"
    )
