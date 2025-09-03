import streamlit as st
import pandas as pd

# --------------------------
# Load Excel lookup data
# --------------------------
file_path = "CABLE SIZE CALCULATOR.xlsx"
lookup_df = pd.read_excel(file_path, sheet_name="Lookup")

# Clean up dataframe
lookup_df.columns = lookup_df.iloc[0]
lookup_df = lookup_df.drop(0).reset_index(drop=True)

# Convert numeric columns
lookup_df["3-Phase Load (kW)"] = pd.to_numeric(lookup_df["3-Phase Load (kW)"], errors="coerce")
lookup_df["1-Phase Load (kW)"] = pd.to_numeric(lookup_df["1-Phase Load (kW)"], errors="coerce")

# --------------------------
# Streamlit Page Config
# --------------------------
st.set_page_config(page_title="Cable Size Calculator", page_icon="⚡", layout="wide")

# --------------------------
# Custom CSS for styling
# --------------------------
st.markdown("""
    <style>
    .main {
        background-color: #0f0f1a;
    }
    .calculator-box {
        background: #1e1e2f;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 0 20px rgba(0,0,0,0.5);
        text-align: center;
        color: white;
    }
    .result-card {
        background: #2d2d44;
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        margin: 12px 0;
        box-shadow: 0 0 10px rgba(0,0,0,0.3);
    }
    .result-title {
        font-size: 16px;
        color: #00e6ac;
    }
    .result-value {
        font-size: 26px;
        font-weight: bold;
        color: #ffffff;
    }
    .stButton > button {
        width: 100%;
        font-size: 18px !important;
        padding: 12px 0 !important;
        border-radius: 10px;
    }
    @media (max-width: 768px) {
        .result-title {
            font-size: 14px;
        }
        .result-value {
            font-size: 22px;
        }
        .stButton > button {
            font-size: 16px !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

# --------------------------
# App Title
# --------------------------
st.markdown("<h1 style='text-align:center; color:#00e6ac;'>⚡ Cable Size Calculator</h1>", unsafe_allow_html=True)

# --------------------------
# User Input Section
# --------------------------
with st.container():
    st.markdown("<div class='calculator-box'>", unsafe_allow_html=True)

    col1, col2 = st.columns([1,1])
    with col1:
        phase = st.radio("Select Phase:", ["1-Phase", "3-Phase"], horizontal=True)
    with col2:
        load_kw = st.number_input("Enter Load (kW):", min_value=0.1, step=0.1, format="%.2f")

    col3, col4 = st.columns(2)
    with col3:
        calculate = st.button("🔢 Calculate")
    with col4:
        reset = st.button("♻ Reset")

    st.markdown("</div>", unsafe_allow_html=True)

# --------------------------
# Lookup Function
# --------------------------
def get_lookup_result(load, phase_type):
    if phase_type == "3-Phase":
        table = lookup_df[["3-Phase Load (kW)", "Cu Size", "RUN", "ECC Size", "Breaker (A)"]]
        col_names = ["Load (kW)", "Cable Size", "Runs", "ECC Size", "Breaker (A)"]
    else:
        table = lookup_df[["1-Phase Load (kW)", "Cu Size", "RUN", "ECC Size", "Breaker (A)"]]
        col_names = ["Load (kW)", "Cable Size", "Runs", "ECC Size", "Breaker (A)"]

    table.columns = col_names
    row = table[table["Load (kW)"] >= load].head(1)
    return None if row.empty else row.iloc[0]

# --------------------------
# Show Results
# --------------------------
if calculate:
    result = get_lookup_result(load_kw, phase)
    if result is None:
        st.error("⚠️ Load exceeds available lookup table range.")
    else:
        st.markdown("<h3 style='text-align:center; color:#00e6ac;'>📊 Results</h3>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"<div class='result-card'><div class='result-title'>Cable Size</div><div class='result-value'>{result['Cable Size']}</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='result-card'><div class='result-title'>ECC Size</div><div class='result-value'>{result['ECC Size']}</div></div>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"<div class='result-card'><div class='result-title'>Breaker (A)</div><div class='result-value'>{result['Breaker (A)']}</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='result-card'><div class='result-title'>Number of Runs</div><div class='result-value'>{result['Runs']}</div></div>", unsafe_allow_html=True)

if reset:
    st.experimental_rerun()
