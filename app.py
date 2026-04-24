import streamlit as st
import pandas as pd
from src.loader import df


st.title("Vulnerability Prioritization Dashboard")
st.dataframe(df)
