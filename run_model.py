import streamlit as st
import pandas as pd

st.markdown(
    """
    <style>
        @keyframes su {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .su{
            animation: su 0.8s cubic-bezier(0.25, 1, 0.5, 1) forwards;
        }
    </style>
    <div class="su">
        <h1 style="font-size=90px;color:#1C83E1">Classification App</h1>
    </div>
    """, 
    unsafe_allow_html=True
)
a=st.selectbox("Choose input type",["JPEG","PNG"],index=None,placeholder="Upload Image")
st.file_uploader("Choose an image",["JPEG","PNG"],True)
c=st.button("Classify")