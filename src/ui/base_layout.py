import streamlit as st

def style_background_home():
    st.markdown("""
    <style>
        .stApp {
            background:#674a7d !important;
        }
        .stApp div[data-testid="stColumn"] {
            background-color:#d9b6f2 !important;
            padding:1.5rem !important;
            border-radius: 1rem !important;
        }        
    </style>


    """, unsafe_allow_html=True)

def style_background_dashboard():
    
    
    st.markdown("""
    <style>
        .stApp {
            background:#d9b6f2 !important;
        }
        
    </style>


    """, unsafe_allow_html=True)

def style_base_layout():
    
    
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Passion+One:wght@400;700;900&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
        
        #MainMenu, footer, header {
            visibility: hidden;
        }
        .block_container {
            padding-top : 0.5rem !important;
        }
      
        h3, h4, p {
            font-family: 'Outfit', sans-serif;
        }
        h1 {
            font-family: 'Passion One', sans-serif !important;
            font-size: 5.5rem !important;
            line-height:1.1 !important;
            margin-bottom:0rem !important;
            

        }

        h2 {
            font-family: 'Passion One', sans-serif !important;
            # font-family: 'Passion One', sans-serif !important;
            font-size: 2.5rem !important;
            line-height:1.1 !important;
            margin-bottom:0rem !important;
            # color: #FFFFFF !important;
        }

        button[data-testid="stBaseButton-primary"] {
            border-radius: 1.5rem !important;
            background: orange !important;
            color: white !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
        }

        button[data-testid="stBaseButton-secondary"] {
            border-radius: 1.5rem !important;
            background: #702ca3 !important;
            color: white !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
        }

        button[data-testid="stBaseButton-tertiary"] {
            border-radius: 1.5rem !important;
            background: black !important;
            color: white !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
        }
        button:hover{
        transform :scale(1.08) }

    </style>


    """, unsafe_allow_html=True)

