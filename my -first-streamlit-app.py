
import streamlit as st
import pandas as pd
import numpy as np
st.title("Hello World")
with st.sidebar:
    st.header("About app")
    st.write("This is my first app!")


st.header('This is header with divider',divider='rainbow')
st.markdown("This is my created markdown")

st.subheader("st columns ")
col1,  col2 = st.columns(2)
with col1:
    x= st.slider("Select x value", 1, 10)
    with col2:
        st.write("The value of :blue[***x***] is:",x)

st.subheader("st.area chart")
chart_data =pd.DataFrame(np.random.randn(100,3),columns=["a","b","c"])
st.area_chart(chart_data)