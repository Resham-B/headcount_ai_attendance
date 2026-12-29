import streamlit as st

def home_header():
    logo_url = "https://i.postimg.cc/Twtk9vNs/headcount-logo.png"
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center">
        <img src='{logo_url}' style='height:100px;' />
        <h1 style='color:white'>Smart Class</h1>
        </div>
   """, unsafe_allow_html= True)

def header_dashboard():
    logo_url = "https://i.postimg.cc/Twtk9vNs/headcount-logo.png"
    # st.set_page_config(layout="wide")
    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:center; gap:10px">
        <img src='{logo_url}' style='height:85px;' />   
        <h2 style='text-align:left; color:white'>Smart<br/>Class</h2>
        </div>   
      """, unsafe_allow_html=True)
    

    
