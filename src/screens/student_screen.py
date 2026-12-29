import streamlit as st
from src.ui.base_layout import style_background_dashboard,style_base_layout
from src.components.header import header_dashboard 
from src.components.footer import footer_home

def student_screen():
    style_base_layout()
    style_background_dashboard()
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to homepage", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['login_type'] = None
            st.rerun()
    
    st.space()
    st.header('Login using FaceID', text_alignment='center')
    photo_source = st.camera_input("Position your face in the center")
    footer_home()
