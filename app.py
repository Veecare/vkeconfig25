import streamlit as st

# Define orbitals
orbitals_order = [
    {"name": "1s"},
    {"name": "2s"},
    {"name": "2p"},
    {"name": "3s"},
    {"name": "3p"},
    {"name": "4s"},
    {"name": "3d"},
    {"name": "4p"},
    {"name": "5s"},
    {"name": "4d"},
    {"name": "5p"},
    {"name": "6s"},
    {"name": "4f"},
    {"name": "5d"},
    {"name": "6p"},
    {"name": "7s"},
    {"name": "5f"},
    {"name": "6d"},
    {"name": "7p"},
]

# Initialize session state safely
if "electrons" not in st.session_state:
    st.session_state.electrons = {orb["name"]: 0 for orb in orbitals_order}

if "selected_orbital" not in st.session_state:
    st.session_state.selected_orbital = orbitals_order[0]["name"]

if "total_electrons" not in st.session_state:
    st.session_state.total_electrons = 0

# Example Streamlit UI
st.title("Electron Configuration")
st.write("Current electrons:", st.session_state.electrons)

# Optional: Add a select box to choose an orbital
st.session_state.selected_orbital = st.selectbox(
    "Select Orbital",
    [orb["name"] for orb in orbitals_order],
    index=0
)

# Input electrons for selected orbital
electron_count = st.number_input(
    f"Electrons in {st.session_state.selected_orbital}",
    min_value=0,
    max_value=14,
    value=st.session_state.electrons[st.session_state.selected_orbital],
    step=1
)
st.session_state.electrons[st.session_state.selected_orbital] = electron_count

# Show total electrons
st.session_state.total_electrons = sum(st.session_state.electrons.values())
st.write("Total electrons:", st.session_state.total_electrons)
