import streamlit as st

from src.components.header import home_header 
from src.components.footer import footer_home
from src.ui.base_layout import style_background_home,style_base_layout

def home_screen():
    
    home_header()
    style_base_layout()
    style_background_home()

    col1, col2 = st.columns(2 , gap="xxlarge")

    with col1:
        st.header("Are you a teacher?")
        st.image('src/ui/teacher_img.png', width=180)
        if st.button('Teacher portal', icon=":material/double_arrow:", icon_position='right'):
            st.session_state['login_type']='teacher'
            st.rerun()
    with col2:
        st.header("Are you a student?")
        st.image("src/ui/student_img.png", width=180)
        if st.button('Student portal', icon=":material/double_arrow:", icon_position='right'):
            st.session_state['login_type']='student'
            st.rerun()
    footer_home()  