import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Mechanical Unit Converter", layout="centered")

# --- Header Section (Student Info) ---
st.title("Mechanical Unit Converter & Material Density Checker")
st.subheader("Student Information")
st.info(f"**Name:** Mudassir Hussain  \n**Roll Number:** 25-ME-24")

st.divider()

# --- Sidebar / Navigation ---
option = st.sidebar.selectbox("Choose a Function", ["Unit Converter", "Material Density Checker"])

# --- Function 1: Unit Converter ---
if option == "Unit Converter":
    st.header("⚙️ Mechanical Unit Converter")
    
    conversion_type = st.selectbox("Select Conversion Category", ["Pressure", "Power", "Force"])
    
    col1, col2 = st.columns(2)
    
    if conversion_type == "Pressure":
        val = col1.number_input("Enter Value (PSI)", value=1.0)
        # 1 PSI = 6894.76 Pascals
        col2.metric("Result (Pascals)", f"{val * 6894.76:,.2f} Pa")
        
    elif conversion_type == "Power":
        val = col1.number_input("Enter Value (Horsepower - hp)", value=1.0)
        # 1 hp = 745.7 Watts
        col2.metric("Result (Watts)", f"{val * 745.7:,.2f} W")
        
    elif conversion_type == "Force":
        val = col1.number_input("Enter Value (Pounds-force - lbf)", value=1.0)
        # 1 lbf = 4.44822 Newtons
        col2.metric("Result (Newtons)", f"{val * 4.44822:,.2f} N")

# --- Function 2: Material Density Checker ---
else:
    st.header("🧪 Material Density Checker")
    st.write("Select a common mechanical material to see its approximate density.")
    
    # Standard densities in kg/m^3
    materials = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Cast Iron": 7200,
        "Titanium": 4500,
        "Water": 1000
    }
    
    selected_material = st.selectbox("Select Material", list(materials.keys()))
    density = materials[selected_material]
    
    st.success(f"The density of **{selected_material}** is approximately **{density} kg/m³**.")
    
    # Simple Mass Calculator
    st.subheader("Mass Calculator")
    volume = st.number_input("Enter Volume (m³)", min_value=0.0, value=1.0)
    mass = volume * density
    st.write(f"The calculated mass for {volume} m³ of {selected_material} is **{mass:,.2f} kg**.")

# --- Footer ---
st.divider()
st.caption("Developed for Mechanical Engineering Coursework")
