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
        st.image('https://cdn-icons-png.flaticon.com/512/8363/8363745.png', width=180)
        if st.button('Teacher portal',type='primary', icon=":material/double_arrow:", icon_position='right'):
            st.session_state['login_type']='teacher'
            st.rerun()
    with col2:
        st.header("Are you a student?")
        st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQxbapwLZkZ-SsZfJ4GHuvbJdzsBRRJCnlxPZy45kuUBw&s=10", width=180)
        if st.button('Student portal', icon=":material/double_arrow:", icon_position='right'):
            st.session_state['login_type']='student'
            st.rerun()
    footer_home()