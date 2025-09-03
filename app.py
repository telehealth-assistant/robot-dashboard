import streamlit as st

st.set_page_config(layout="wide")

# --- Custom CSS ---
st.markdown("""
    <style>
        body {
            background: linear-gradient(to right, #141E30, #243B55);
            color: white;
        }
        .stButton>button {
            font-size: 20px !important;
            font-weight: bold !important;
            padding: 15px 25px !important;
            border-radius: 12px !important;
            background-color: #1ABC9C !important;
            color: white !important;
            border: none !important;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
            transition: 0.3s;
        }
        .stButton>button:hover {
            background-color: #16A085 !important;
            transform: scale(1.05);
        }
        .manual-title {
            font-size: 28px;
            font-weight: bold;
            text-align: center;
            padding: 15px;
            background-color: #F39C12;
            border-radius: 10px;
            color: black;
        }
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.markdown(
    "<h1 style='text-align: center; color: #F8C471;'>🚀 Smart Drainage Cleaning Robot Dashboard</h1>",
    unsafe_allow_html=True
)

# --- Layout ---
col1, col2 = st.columns(2)

# --- Camera Section ---
with col1:
    st.markdown("## 📷 Camera Dashboard")
    st.image("https://via.placeholder.com/600x400.png?text=CAMERA+DASHBOARD",
             caption="Camera Feed Placeholder", use_container_width=True)

# --- Control Section ---
with col2:
    st.markdown("## 🎮 Robot Control Panel")

    manual_mode = st.toggle("🔓 Enable Manual Control")

    if not manual_mode:
        st.markdown(
            "<div style='padding:20px; text-align:center; background-color:#FAD7A0; "
            "border-radius:12px; font-size:26px; font-weight:bold; color:#922B21;'>"
            "🤖 ROBOT IN AUTOMATIC CLEANING MODE 🤖</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown("<div class='manual-title'>⚡ MANUAL CONTROL MODE ⚡</div>", unsafe_allow_html=True)

        # --- Track movement states ---
        if "movement" not in st.session_state:
            st.session_state.movement = "STOPPED"

        def toggle_move(direction):
            if st.session_state.movement == direction:
                st.session_state.movement = "STOPPED"
            else:
                st.session_state.movement = direction

        st.markdown("### 🔼 Movement Controls")
        colA, colB, colC = st.columns([1,1,1])

        with colB:
            if st.button("⬆️ FORWARD", use_container_width=True):
                toggle_move("FORWARD")

        with colA:
            if st.button("⬅️ LEFT", use_container_width=True):
                toggle_move("LEFT")

        with colC:
            if st.button("➡️ RIGHT", use_container_width=True):
                toggle_move("RIGHT")

        with colB:
            if st.button("⬇️ BACKWARD", use_container_width=True):
                toggle_move("BACKWARD")

        colD, colE = st.columns(2)
        with colD:
            if st.button("↖️ DIAGONAL LEFT", use_container_width=True):
                toggle_move("DIAG_LEFT")
        with colE:
            if st.button("↗️ DIAGONAL RIGHT", use_container_width=True):
                toggle_move("DIAG_RIGHT")

        st.markdown(f"### 📌 Current Movement: **{st.session_state.movement}**")

        st.divider()

        # Cleaning Controls
        st.markdown("### 🧹 Cleaning Controls")
        colX, colY = st.columns(2)
        with colX:
            if st.button("🧪 SPRAYER ON", use_container_width=True):
                st.success("Enzyme Sprayer Activated")
        with colY:
            if st.button("🧪 SPRAYER OFF", use_container_width=True):
                st.warning("Enzyme Sprayer Deactivated")

        colP, colQ = st.columns(2)
        with colP:
            if st.button("⚙️ START BLADES", use_container_width=True):
                st.success("Blades Started")
        with colQ:
            if st.button("⏹️ STOP BLADES", use_container_width=True):
                st.warning("Blades Stopped")

        st.divider()

        # Finish Button
        if st.button("✅ FINISH PROCESS", use_container_width=True):
            st.balloons()
            st.success("Process Completed Successfully 🎉")

