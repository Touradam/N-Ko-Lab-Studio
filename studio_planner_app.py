import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json

# Page configuration
st.set_page_config(
    page_title="ߛߋߒߖߘߍ߬ߞߘߐ ߢߊߢߌߣߌ߲ ߝߊ߬ߞߊ߲߬ ߛߓߍ߫ ߘߐ߫",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    .category-header {
        background-color: #e1e5eb;
        padding: 0.5rem;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for data persistence
if 'equipment_data' not in st.session_state:
    st.session_state.equipment_data = None
if 'exchange_rate' not in st.session_state:
    st.session_state.exchange_rate = 9000.0
if 'budget_limit' not in st.session_state:
    st.session_state.budget_limit = 50000.0

# Priority mapping function (defined early for use in auto-load)
def map_priority_to_french(priority):
    """Map English priority to French"""
    mapping = {
        "Essential": "Essentiel",
        "Important": "Important", 
        "Optional": "Optionnel"
    }
    return mapping.get(priority, priority)

# Auto-load saved data if it exists
if st.session_state.equipment_data is None:
    try:
        with open('studio_budget.json', 'r', encoding='utf-8') as f:
            load_data = json.load(f)
            df_loaded = pd.DataFrame(load_data['equipment'])
            # Convert priorities to French if they're in English
            if 'Priority' in df_loaded.columns:
                df_loaded["Priority"] = df_loaded["Priority"].apply(lambda x: map_priority_to_french(x) if x in ["Essential", "Important", "Optional"] else x)
            st.session_state.equipment_data = df_loaded
            st.session_state.exchange_rate = load_data.get('exchange_rate', 9000.0)
            st.session_state.budget_limit = load_data.get('budget_limit', 50000.0)
    except (FileNotFoundError, json.JSONDecodeError):
        pass  # No saved data, use defaults

# Title and description
st.markdown('<p class="main-header">ߛߋߒߖߘߍ߬ߞߘߐ ߢߊߢߌߣߌ߲ ߝߊ߬ߞߊ߲߬ ߛߓߍ߫ ߘߐ߫</p>', unsafe_allow_html=True)

# --- Sidebar controls ---
st.sidebar.title("Paramètres")

# Exchange rate
st.session_state.exchange_rate = st.sidebar.number_input(
    "Taux de change USD → GNF",
    min_value=1.0,
    max_value=20000.0,
    value=st.session_state.exchange_rate,
    step=100.0,
    help="Entrez le taux de conversion actuel de 1 USD en GNF.",
)

# Budget limit
st.session_state.budget_limit = st.sidebar.number_input(
    "Limite de budget (USD)",
    min_value=0.0,
    value=st.session_state.budget_limit,
    step=1000.0,
    help="Définissez votre budget maximum en USD.",
)

st.sidebar.markdown("---")
st.sidebar.subheader("Gestion des données")

# Save functionality
if st.sidebar.button("Enregistrer les données", use_container_width=True):
    if st.session_state.equipment_data is not None:
        save_data = {
            'equipment': st.session_state.equipment_data.to_dict('records'),
            'exchange_rate': st.session_state.exchange_rate,
            'budget_limit': st.session_state.budget_limit,
            'last_updated': datetime.now().isoformat()
        }
        with open('studio_budget.json', 'w', encoding='utf-8') as f:
            json.dump(save_data, f, indent=2)
        st.sidebar.success("Données enregistrées !")

# --- Initial data ---
def get_initial_data():
    return [
        # Camera & Video
        {"Category": "Camera", "Item": "Sony ZV-E10", "Link": "https://amzn.to/4jf5C6p", "Priority": "Essentiel"},
        {"Category": "Camera", "Item": "Camera Cage", "Link": "https://amzn.to/42hfsPe", "Priority": "Essentiel"},
        {"Category": "Camera", "Item": "Sigma 16mm Lens", "Link": "https://amzn.to/429vniq", "Priority": "Essentiel"},
        {"Category": "Camera", "Item": "VT-20 Tripod", "Link": "https://amzn.to/3BZ3Eq7", "Priority": "Essentiel"},
        {"Category": "Camera Power", "Item": "NPF Adapter Plate", "Link": "https://amzn.to/3GyJgxL", "Priority": "Essentiel"},
        {"Category": "Camera Power", "Item": "Dummy Battery", "Link": "https://amzn.to/439dkc8", "Priority": "Essentiel"},
        {"Category": "Camera Power", "Item": "Best NPF Battery", "Link": "https://amzn.to/3ExVLcu", "Priority": "Important"},
        {"Category": "Camera Power", "Item": "NPF Alternative", "Link": "https://amzn.to/4jzSg4s", "Priority": "Optionnel"},
        {"Category": "Camera Power", "Item": "Dummy Battery w/ Wall Plug", "Link": "https://amzn.to/429lhh9", "Priority": "Important"},
        {"Category": "Camera Media", "Item": "SD Cards (V30/V60)", "Link": "", "Priority": "Essentiel"},
        {"Category": "Camera Media", "Item": "SD Card Reader", "Link": "", "Priority": "Essentiel"},
        {"Category": "Camera Media", "Item": "Camera Cleaning Kit", "Link": "", "Priority": "Important"},
        {"Category": "Camera Media", "Item": "Lens Cleaning Kit", "Link": "", "Priority": "Important"},
        
        # Teleprompter
        {"Category": "Teleprompter", "Item": "Elgato Prompter", "Link": "https://amzn.to/42fhvDf", "Priority": "Important"},
        {"Category": "Teleprompter", "Item": "Teleprompter Remote", "Link": "", "Priority": "Important"},
        {"Category": "Teleprompter", "Item": "Tablet/Phone for Prompter", "Link": "", "Priority": "Important"},
        
        # Lighting
        {"Category": "Lighting", "Item": "Studio Lights", "Link": "https://amzn.to/3ElS9cO", "Priority": "Essentiel"},
        {"Category": "Lighting", "Item": "Softboxes/Diffusers", "Link": "", "Priority": "Essentiel"},
        {"Category": "Lighting", "Item": "Light Stands", "Link": "", "Priority": "Essentiel"},
        {"Category": "Lighting", "Item": "RGB Accent Lights", "Link": "", "Priority": "Optionnel"},
        {"Category": "Lighting", "Item": "Back/Hair Light", "Link": "", "Priority": "Important"},
        {"Category": "Lighting", "Item": "Reflector", "Link": "", "Priority": "Important"},
        
        # Audio
        {"Category": "Audio", "Item": "RE320 Microphone", "Link": "https://amzn.to/4aMbf8s", "Priority": "Essentiel"},
        {"Category": "Audio", "Item": "Mic Arm", "Link": "https://amzn.to/4fXoHHl", "Priority": "Essentiel"},
        {"Category": "Audio", "Item": "Scarlett Solo", "Link": "https://amzn.to/3WoAXcX", "Priority": "Essentiel"},
        {"Category": "Audio", "Item": "DT-770 PRO Headphones", "Link": "https://amzn.to/4hhov72", "Priority": "Essentiel"},
        {"Category": "Audio", "Item": "XLR Cable", "Link": "", "Priority": "Essentiel"},
        {"Category": "Audio", "Item": "Pop Filter", "Link": "", "Priority": "Important"},
        {"Category": "Audio", "Item": "Shock Mount", "Link": "", "Priority": "Important"},
        
        # Computer & Accessories
        {"Category": "Computer", "Item": "MacBook", "Link": "https://amzn.to/4g9Cg6C", "Priority": "Essentiel"},
        {"Category": "Computer", "Item": "Anker USB Hub", "Link": "https://a.co/d/7jcgLCo", "Priority": "Essentiel"},
        {"Category": "Computer", "Item": "Laptop Stand", "Link": "https://amzn.to/3E6AfdX", "Priority": "Important"},
        {"Category": "Computer", "Item": "MX Master 3S Mouse", "Link": "https://amzn.to/4jxgNHQ", "Priority": "Important"},
        {"Category": "Computer", "Item": "MX Keys Keyboard", "Link": "https://a.co/d/cTXPhzA", "Priority": "Important"},
        {"Category": "Editing Essentials", "Item": "External SSD", "Link": "", "Priority": "Essentiel"},
        {"Category": "Editing Essentials", "Item": "Backup HDD (4–8 TB)", "Link": "", "Priority": "Essentiel"},
        {"Category": "Editing Essentials", "Item": "UPS Battery Backup", "Link": "", "Priority": "Important"},
        {"Category": "Editing Essentials", "Item": "HDMI Cables", "Link": "", "Priority": "Important"},
        {"Category": "Editing Essentials", "Item": "Cable Management Kit", "Link": "", "Priority": "Optionnel"},
        
        # Furniture
        {"Category": "Furniture", "Item": "Studio Desk", "Link": "", "Priority": "Essentiel"},
        {"Category": "Furniture", "Item": "Ergonomic Chair", "Link": "", "Priority": "Essentiel"},
        {"Category": "Furniture", "Item": "Guest Chair", "Link": "", "Priority": "Optionnel"},
        {"Category": "Furniture", "Item": "Side Table", "Link": "", "Priority": "Optionnel"},
        {"Category": "Furniture", "Item": "Storage Cabinet", "Link": "", "Priority": "Important"},
        {"Category": "Furniture", "Item": "Cable Tray", "Link": "", "Priority": "Optionnel"},
        
        # Accessories & Rigging
        {"Category": "Accessories", "Item": "Cup Holder", "Link": "https://amzn.to/40kZd0H", "Priority": "Optionnel"},
        {"Category": "Accessories", "Item": "SmallRig Arm + Clamp", "Link": "https://amzn.to/4g757Zj", "Priority": "Important"},
        {"Category": "Accessories", "Item": "Phone Holder", "Link": "https://amzn.to/3WqNNY9", "Priority": "Optionnel"},
        
        # Cables & Power
        {"Category": "Cables & Power", "Item": "Surge Power Strip", "Link": "", "Priority": "Essentiel"},
        {"Category": "Cables & Power", "Item": "Velcro Cable Ties", "Link": "", "Priority": "Important"},
        {"Category": "Cables & Power", "Item": "USB-C Cables", "Link": "", "Priority": "Essentiel"},
        {"Category": "Cables & Power", "Item": "Power Extension Cords", "Link": "", "Priority": "Important"},
        
        # Misc
        {"Category": "Misc", "Item": "Cleaning Cloths", "Link": "", "Priority": "Optionnel"},
        {"Category": "Misc", "Item": "Air Blower", "Link": "", "Priority": "Optionnel"},
        
        # Acoustic / Decoration
        {"Category": "Acoustics", "Item": "Wood Slat Panels", "Link": "https://amzn.to/42lvDuK", "Priority": "Important"},
        {"Category": "Acoustics", "Item": "Acoustic Foam Panels", "Link": "", "Priority": "Important"},
        {"Category": "Acoustics", "Item": "Bass Traps", "Link": "", "Priority": "Optionnel"},
        {"Category": "Decoration", "Item": "Plants / Greenery", "Link": "", "Priority": "Optionnel"},
        {"Category": "Decoration", "Item": "N'Ko Lab Logo Sign", "Link": "", "Priority": "Important"},
        {"Category": "Decoration", "Item": "Wall Shelves", "Link": "", "Priority": "Optionnel"},
    ]

# Load or initialize data
if st.session_state.equipment_data is None:
    df = pd.DataFrame(get_initial_data())
    
    # Convert priorities to French
    df["Priority"] = df["Priority"].apply(map_priority_to_french)
    
    # Add editable columns
    df["Include"] = True
    df["Price_USD"] = 0.0
    df["Quantity"] = 1
    df["Image_URL"] = ""
    df["Notes"] = ""
    
    st.session_state.equipment_data = df
else:
    df = st.session_state.equipment_data
    # Ensure priorities are in French
    df["Priority"] = df["Priority"].apply(lambda x: map_priority_to_french(x) if x in ["Essential", "Important", "Optional"] else x)

# --- Main content area ---

# Create tabs
tab1, tab2 = st.tabs(["Liste d'équipement", "Liste mise à jour avec prix"])

with tab1:
    # Search control
    search_term = st.text_input("Rechercher des articles", placeholder="Tapez pour rechercher...")
    
    # Apply search filter
    if search_term:
        filtered_df = df[
            df["Item"].str.contains(search_term, case=False, na=False)
        ].copy()
    else:
        filtered_df = df.copy()
    
    filtered_df = filtered_df.reset_index(drop=True)
    
    # Equipment Table
    st.subheader("Tableau d'équipement")
    
    # Data editor with improved configuration
    edited_df = st.data_editor(
        filtered_df,
        num_rows="fixed",
        hide_index=True,
        use_container_width=True,
        column_config={
            "Include": st.column_config.CheckboxColumn(
                "Inclure",
                help="Cochez pour inclure cet article dans votre budget",
                default=True
            ),
            "Category": st.column_config.TextColumn(
                "Catégorie",
                disabled=True,
            ),
            "Item": st.column_config.TextColumn(
                "Article",
                width="large",
            ),
            "Priority": st.column_config.SelectboxColumn(
                "Priorité",
                options=["Essentiel", "Important", "Optionnel"],
                required=True,
            ),
            "Price_USD": st.column_config.NumberColumn(
                "Prix (USD)",
                min_value=0.0,
                step=1.0,
                format="$%.2f",
            ),
            "Quantity": st.column_config.NumberColumn(
                "Qté",
                min_value=0,
                step=1,
            ),
            "Link": st.column_config.LinkColumn(
                "Lien",
            ),
            "Image_URL": st.column_config.TextColumn(
                "URL de l'image",
                help="Optionnel : collez une URL d'image directe"
            ),
            "Notes": st.column_config.TextColumn(
                "Notes",
                help="Ajoutez des notes ou commentaires sur cet article"
            ),
        },
        column_order=["Include", "Category", "Item", "Priority", "Price_USD", "Quantity", "Link", "Notes", "Image_URL"],
    )

    # Update session state
    st.session_state.equipment_data.update(edited_df)

    # Calculate totals
    included = edited_df[edited_df["Include"] == True].copy()
    included["Subtotal_USD"] = included["Price_USD"] * included["Quantity"]
    total_usd = included["Subtotal_USD"].sum()
    total_gnf = total_usd * st.session_state.exchange_rate
    budget_remaining = st.session_state.budget_limit - total_usd
    budget_percentage = (total_usd / st.session_state.budget_limit * 100) if st.session_state.budget_limit > 0 else 0

    # Display summary metrics
    st.markdown("---")
    st.subheader("Résumé du budget")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric("Total d'articles", len(included))

    with col2:
        st.metric("Coût total (USD)", f"${total_usd:,.2f}")

    with col3:
        st.metric("Coût total (GNF)", f"{total_gnf:,.0f} GNF")

    with col4:
        st.metric(
            "Budget restant", 
            f"${budget_remaining:,.2f}",
            delta=f"{budget_remaining:,.2f}",
            delta_color="normal" if budget_remaining >= 0 else "inverse"
        )

    with col5:
        st.metric("Budget utilisé", f"{budget_percentage:.1f}%")

    # Budget progress bar
    if st.session_state.budget_limit > 0:
        progress_color = "normal" if budget_percentage <= 100 else "inverse"
        st.progress(min(budget_percentage / 100, 1.0))
    
        if budget_percentage > 100:
            st.error(f"Vous dépassez le budget de ${total_usd - st.session_state.budget_limit:,.2f} !")
        elif budget_percentage > 90:
            st.warning(f"Vous utilisez {budget_percentage:.1f}% de votre budget.")
        else:
            st.success(f"Vous êtes dans le budget ({budget_percentage:.1f}% utilisé).")

with tab2:
    st.subheader("Liste d'équipement mise à jour avec prix")
    
    # Create the priced equipment data
    priced_data = [
        {"Category": "Camera", "Item": "Sony ZV-E10", "Priority": "Essentiel", "Price_USD": 650, "Quantity": 1, "Link": "https://amzn.to/4jf5C6p", "Notes": "APS-C vlog-focused body with good 4K and strong autofocus; body-only price typically in mid-$600s new."},
        {"Category": "Camera", "Item": "Camera Cage", "Priority": "Essentiel", "Price_USD": 60, "Quantity": 1, "Link": "https://amzn.to/42hfsPe", "Notes": "Budget cage for ZV-E10; adds mounting points for arms, mics, and lights."},
        {"Category": "Camera", "Item": "Sigma 16mm Lens", "Priority": "Essentiel", "Price_USD": 400, "Quantity": 1, "Link": "https://amzn.to/429vniq", "Notes": "Fast f/1.4 APS-C prime; popular wide talking-head lens."},
        {"Category": "Camera", "Item": "VT-20 Tripod", "Priority": "Essentiel", "Price_USD": 80, "Quantity": 1, "Link": "https://amzn.to/3BZ3Eq7", "Notes": "Aluminum video tripod with fluid head; good for fixed studio camera."},
        {"Category": "Camera Power", "Item": "NPF Adapter Plate", "Priority": "Essentiel", "Price_USD": 30, "Quantity": 1, "Link": "https://amzn.to/3GyJgxL", "Notes": "NP-F to DC adapter plate to power camera or accessories from L-series batteries."},
        {"Category": "Camera Power", "Item": "Dummy Battery", "Priority": "Essentiel", "Price_USD": 25, "Quantity": 1, "Link": "https://amzn.to/439dkc8", "Notes": "DC coupler dummy battery for continuous external power to the camera."},
        {"Category": "Camera Power", "Item": "Best NPF Battery", "Priority": "Important", "Price_USD": 50, "Quantity": 1, "Link": "https://amzn.to/3ExVLcu", "Notes": "High-capacity NP-F style battery for long recording sessions."},
        {"Category": "Camera Power", "Item": "NPF Alternative", "Priority": "Optionnel", "Price_USD": 30, "Quantity": 1, "Link": "https://amzn.to/4jzSg4s", "Notes": "Lower-cost NP-F compatible pack; good as backup."},
        {"Category": "Camera Power", "Item": "Dummy Battery w/ Wall Plug", "Priority": "Important", "Price_USD": 35, "Quantity": 1, "Link": "https://amzn.to/429lhh9", "Notes": "AC adapter kit that powers camera directly from mains; ideal for studio."},
        {"Category": "Camera Media", "Item": "SD Cards (V30/V60)", "Priority": "Essentiel", "Price_USD": 30, "Quantity": 1, "Link": "", "Notes": "64–128 GB UHS-I V30 cards are usually enough for 4K; V60 if you want extra headroom."},
        {"Category": "Camera Media", "Item": "SD Card Reader", "Priority": "Essentiel", "Price_USD": 20, "Quantity": 1, "Link": "", "Notes": "USB-C UHS-II reader recommended for faster offload to MacBook."},
        {"Category": "Camera Media", "Item": "Camera Cleaning Kit", "Priority": "Important", "Price_USD": 20, "Quantity": 1, "Link": "", "Notes": "Basic kit with brush, blower, and solution for sensor/body cleaning."},
        {"Category": "Camera Media", "Item": "Lens Cleaning Kit", "Priority": "Important", "Price_USD": 15, "Quantity": 1, "Link": "", "Notes": "Lens wipes and solution; keep one pack dedicated to optics only."},
        {"Category": "Teleprompter", "Item": "Elgato Prompter", "Priority": "Important", "Price_USD": 280, "Quantity": 1, "Link": "https://amzn.to/42fhvDf", "Notes": "USB-C all-in-one teleprompter with built-in display; street price just under $280."},
        {"Category": "Teleprompter", "Item": "Teleprompter Remote", "Priority": "Important", "Price_USD": 30, "Quantity": 1, "Link": "", "Notes": "Bluetooth clicker/remote to scroll scripts hands-free."},
        {"Category": "Teleprompter", "Item": "Tablet/Phone for Prompter", "Priority": "Important", "Price_USD": 250, "Quantity": 1, "Link": "", "Notes": "Midrange Android tablet or used iPad works well as a dedicated script display."},
        {"Category": "Lighting", "Item": "Studio Lights", "Priority": "Essentiel", "Price_USD": 260, "Quantity": 1, "Link": "https://amzn.to/3ElS9cO", "Notes": "Two- or three-light LED kit; dimmable with decent CRI for talking-head setups."},
        {"Category": "Lighting", "Item": "Softboxes/Diffusers", "Priority": "Essentiel", "Price_USD": 80, "Quantity": 1, "Link": "", "Notes": "Softboxes or umbrellas to soften studio lights and reduce harsh shadows."},
        {"Category": "Lighting", "Item": "Light Stands", "Priority": "Essentiel", "Price_USD": 50, "Quantity": 1, "Link": "", "Notes": "Pair of standard 7–9 ft stands to position key and fill lights."},
        {"Category": "Lighting", "Item": "RGB Accent Lights", "Priority": "Optionnel", "Price_USD": 60, "Quantity": 1, "Link": "", "Notes": "Small RGB panels or tubes to add color to background and set mood."},
        {"Category": "Lighting", "Item": "Back/Hair Light", "Priority": "Important", "Price_USD": 80, "Quantity": 1, "Link": "", "Notes": "Compact directional LED to separate subject from background."},
        {"Category": "Lighting", "Item": "Reflector", "Priority": "Important", "Price_USD": 30, "Quantity": 1, "Link": "", "Notes": "Collapsible 5‑in‑1 reflector for fill and subtle lighting control."},
        {"Category": "Audio", "Item": "RE320 Microphone", "Priority": "Essentiel", "Price_USD": 300, "Quantity": 1, "Link": "https://amzn.to/4aMbf8s", "Notes": "Broadcast dynamic mic with variable voicing; typical new price around $300."},
        {"Category": "Audio", "Item": "Mic Arm", "Priority": "Essentiel", "Price_USD": 100, "Quantity": 1, "Link": "https://amzn.to/4fXoHHl", "Notes": "Sturdy boom arm to position mic close while staying out of frame."},
        {"Category": "Audio", "Item": "Scarlett Solo", "Priority": "Essentiel", "Price_USD": 140, "Quantity": 1, "Link": "https://amzn.to/3WoAXcX", "Notes": "Entry-level Focusrite USB interface; clean preamp for one XLR mic."},
        {"Category": "Audio", "Item": "DT-770 PRO Headphones", "Priority": "Essentiel", "Price_USD": 180, "Quantity": 1, "Link": "https://amzn.to/4hhov72", "Notes": "Closed-back monitoring headphones; comfortable for long edits."},
        {"Category": "Audio", "Item": "XLR Cable", "Priority": "Essentiel", "Price_USD": 20, "Quantity": 1, "Link": "", "Notes": "Balanced XLR cable (10–15 ft) from mic to interface."},
        {"Category": "Audio", "Item": "Pop Filter", "Priority": "Important", "Price_USD": 20, "Quantity": 1, "Link": "", "Notes": "Clamp-on pop filter or foam windscreen to control plosives."},
        {"Category": "Audio", "Item": "Shock Mount", "Priority": "Important", "Price_USD": 40, "Quantity": 1, "Link": "", "Notes": "Compatible shock mount to reduce desk vibration and handling noise."},
        {"Category": "Computer", "Item": "MacBook", "Priority": "Essentiel", "Price_USD": 1400, "Quantity": 1, "Link": "https://amzn.to/4g9Cg6C", "Notes": "Base Apple Silicon MacBook; enough for 4K editing workloads."},
        {"Category": "Computer", "Item": "Anker USB Hub", "Priority": "Essentiel", "Price_USD": 40, "Quantity": 1, "Link": "https://a.co/d/7jcgLCo", "Notes": "USB-C hub to add HDMI, USB-A, and card reader ports."},
        {"Category": "Computer", "Item": "Laptop Stand", "Priority": "Important", "Price_USD": 30, "Quantity": 1, "Link": "https://amzn.to/3E6AfdX", "Notes": "Elevates laptop for better ergonomics and cooling."},
        {"Category": "Computer", "Item": "MX Master 3S Mouse", "Priority": "Important", "Price_USD": 100, "Quantity": 1, "Link": "https://amzn.to/4jxgNHQ", "Notes": "Ergonomic mouse with good gesture support for timeline editing."},
        {"Category": "Computer", "Item": "MX Keys Keyboard", "Priority": "Important", "Price_USD": 120, "Quantity": 1, "Link": "https://a.co/d/cTXPhzA", "Notes": "Low-profile keyboard; pairs well with MX mouse for multi-device use."},
        {"Category": "Editing Essentials", "Item": "External SSD", "Priority": "Essentiel", "Price_USD": 120, "Quantity": 1, "Link": "", "Notes": "1–2 TB USB-C NVMe SSD for active video projects."},
        {"Category": "Editing Essentials", "Item": "Backup HDD (4–8 TB)", "Priority": "Essentiel", "Price_USD": 130, "Quantity": 1, "Link": "", "Notes": "Large spinning drive dedicated to backups/archives."},
        {"Category": "Editing Essentials", "Item": "UPS Battery Backup", "Priority": "Important", "Price_USD": 150, "Quantity": 1, "Link": "", "Notes": "Small line-interactive UPS to protect Mac and drives from outages."},
        {"Category": "Editing Essentials", "Item": "HDMI Cables", "Priority": "Important", "Price_USD": 20, "Quantity": 1, "Link": "", "Notes": "A couple of 6–10 ft HDMI 2.0 cables for monitor/teleprompter."},
        {"Category": "Editing Essentials", "Item": "Cable Management Kit", "Priority": "Optionnel", "Price_USD": 25, "Quantity": 1, "Link": "", "Notes": "Includes cable sleeves, clips, and ties for clean studio look."},
        {"Category": "Furniture", "Item": "Studio Desk", "Priority": "Essentiel", "Price_USD": 250, "Quantity": 1, "Link": "", "Notes": "Simple but wide desk (55–63 in) for monitors, arms, and gear."},
        {"Category": "Furniture", "Item": "Ergonomic Chair", "Priority": "Essentiel", "Price_USD": 300, "Quantity": 1, "Link": "", "Notes": "Mesh or padded ergonomic chair; key for long editing sessions."},
        {"Category": "Furniture", "Item": "Guest Chair", "Priority": "Optionnel", "Price_USD": 80, "Quantity": 1, "Link": "", "Notes": "Basic but comfortable chair for visitors or collaborators."},
        {"Category": "Furniture", "Item": "Side Table", "Priority": "Optionnel", "Price_USD": 60, "Quantity": 1, "Link": "", "Notes": "Small side table for plants, accessories, or secondary gear."},
        {"Category": "Furniture", "Item": "Storage Cabinet", "Priority": "Important", "Price_USD": 150, "Quantity": 1, "Link": "", "Notes": "Closed storage to keep lenses, cables, and cases organized and dust-free."},
        {"Category": "Furniture", "Item": "Cable Tray", "Priority": "Optionnel", "Price_USD": 30, "Quantity": 1, "Link": "", "Notes": "Under-desk cable tray to hide power strips and bricks."},
        {"Category": "Accessories", "Item": "Cup Holder", "Priority": "Optionnel", "Price_USD": 25, "Quantity": 1, "Link": "https://amzn.to/40kZd0H", "Notes": "Clamp-on cup holder to keep drinks off main desk surface."},
        {"Category": "Accessories", "Item": "SmallRig Arm + Clamp", "Priority": "Important", "Price_USD": 40, "Quantity": 1, "Link": "https://amzn.to/4g757Zj", "Notes": "Articulating arm plus clamp to mount monitor, light, or mic."},
        {"Category": "Accessories", "Item": "Phone Holder", "Priority": "Optionnel", "Price_USD": 20, "Quantity": 1, "Link": "https://amzn.to/3WqNNY9", "Notes": "Clamp to mount phone for BTS, notes, or secondary angle."},
        {"Category": "Cables & Power", "Item": "Surge Power Strip", "Priority": "Essentiel", "Price_USD": 35, "Quantity": 1, "Link": "", "Notes": "Surge-protected strip with spaced outlets for wall warts."},
        {"Category": "Cables & Power", "Item": "Velcro Cable Ties", "Priority": "Important", "Price_USD": 10, "Quantity": 1, "Link": "", "Notes": "Reusable ties for bundling power and signal cables."},
        {"Category": "Cables & Power", "Item": "USB-C Cables", "Priority": "Essentiel", "Price_USD": 25, "Quantity": 1, "Link": "", "Notes": "Pack of 2–3 USB-C cables for SSDs, hub, and charging."},
        {"Category": "Cables & Power", "Item": "Power Extension Cords", "Priority": "Important", "Price_USD": 25, "Quantity": 1, "Link": "", "Notes": "Two 10–15 ft grounded extensions to reach wall outlets."},
        {"Category": "Misc", "Item": "Cleaning Cloths", "Priority": "Optionnel", "Price_USD": 10, "Quantity": 1, "Link": "", "Notes": "Microfiber packs dedicated to lenses and screens."},
        {"Category": "Misc", "Item": "Air Blower", "Priority": "Optionnel", "Price_USD": 15, "Quantity": 1, "Link": "", "Notes": "Rocket-style blower for sensor and lens dust."},
        {"Category": "Acoustics", "Item": "Wood Slat Panels", "Priority": "Important", "Price_USD": 200, "Quantity": 1, "Link": "https://amzn.to/42lvDuK", "Notes": "Decorative acoustic slat panels; improve sound and visual backdrop."},
        {"Category": "Acoustics", "Item": "Acoustic Foam Panels", "Priority": "Important", "Price_USD": 60, "Quantity": 1, "Link": "", "Notes": "12–24 foam tiles to treat early reflection points."},
        {"Category": "Acoustics", "Item": "Bass Traps", "Priority": "Optionnel", "Price_USD": 80, "Quantity": 1, "Link": "", "Notes": "Corner traps to tame low-frequency buildup in small rooms."},
        {"Category": "Decoration", "Item": "Plants / Greenery", "Priority": "Optionnel", "Price_USD": 40, "Quantity": 1, "Link": "", "Notes": "Mix of real or faux plants to add depth and color behind you."},
        {"Category": "Decoration", "Item": "N'Ko Lab Logo Sign", "Priority": "Important", "Price_USD": 150, "Quantity": 1, "Link": "", "Notes": "Custom LED acrylic or neon-style logo sign."},
        {"Category": "Decoration", "Item": "Wall Shelves", "Priority": "Optionnel", "Price_USD": 60, "Quantity": 1, "Link": "", "Notes": "Floating shelves for small decor, lenses, and props in background."},
    ]
    
    # Create DataFrame
    priced_df = pd.DataFrame(priced_data)
    priced_df["Subtotal_USD"] = priced_df["Price_USD"] * priced_df["Quantity"]
    
    # Display the priced equipment table
    st.dataframe(
        priced_df,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Category": st.column_config.TextColumn("Catégorie", width="medium"),
            "Item": st.column_config.TextColumn("Article", width="large"),
            "Priority": st.column_config.TextColumn("Priorité", width="small"),
            "Price_USD": st.column_config.NumberColumn("Prix (USD)", format="$%.2f"),
            "Quantity": st.column_config.NumberColumn("Qté"),
            "Subtotal_USD": st.column_config.NumberColumn("Sous-total (USD)", format="$%.2f"),
            "Link": st.column_config.LinkColumn("Lien"),
            "Notes": st.column_config.TextColumn("Notes", width="large"),
        },
        column_order=["Category", "Item", "Priority", "Price_USD", "Quantity", "Subtotal_USD", "Link", "Notes"],
    )
    
    # Calculate and display totals
    st.markdown("---")
    st.subheader("Résumé des prix")
    
    total_priced = priced_df["Subtotal_USD"].sum()
    total_priced_gnf = total_priced * st.session_state.exchange_rate
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total d'articles", len(priced_df))
    
    with col2:
        st.metric("Coût total (USD)", f"${total_priced:,.2f}")
    
    with col3:
        st.metric("Coût total (GNF)", f"{total_priced_gnf:,.0f} GNF")
    
    # Breakdown by priority
    st.markdown("---")
    st.subheader("Répartition des coûts par priorité")
    
    priority_costs = priced_df.groupby("Priority")["Subtotal_USD"].sum().sort_values(ascending=False)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        essential_cost = priority_costs.get("Essentiel", 0)
        st.metric("Articles essentiels", f"${essential_cost:,.2f}")
        st.caption(f"{len(priced_df[priced_df['Priority'] == 'Essentiel'])} articles")
    
    with col2:
        important_cost = priority_costs.get("Important", 0)
        st.metric("Articles importants", f"${important_cost:,.2f}")
        st.caption(f"{len(priced_df[priced_df['Priority'] == 'Important'])} articles")
    
    with col3:
        optional_cost = priority_costs.get("Optionnel", 0)
        st.metric("Articles optionnels", f"${optional_cost:,.2f}")
        st.caption(f"{len(priced_df[priced_df['Priority'] == 'Optionnel'])} articles")
    
    # Category breakdown
    st.markdown("---")
    st.subheader("Coût par catégorie")
    
    category_costs = priced_df.groupby("Category")["Subtotal_USD"].sum().sort_values(ascending=False)
    
    for category, cost in category_costs.items():
        percentage = (cost / total_priced * 100)
        st.write(f"**{category}**: ${cost:,.2f} ({percentage:.1f}%)")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    <p><strong>ߛߋߒߖߘߍ߬ߞߘߐ ߢߊߢߌߣߌ߲ ߝߊ߬ߞߊ߲߬ ߛߓߍ߫ ߘߐ߫</strong></p>
    <p>Contribuer à l'émergence de communautés autonomes, éduquées et résilientes, capables de s'adapter aux défis économiques, sociaux et climatiques grâce à l'accès à un savoir pratique, scientifique et culturel dans les langues africaines, à travers l'écriture N'Ko.</p>
</div>
""", unsafe_allow_html=True)
