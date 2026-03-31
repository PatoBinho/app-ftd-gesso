import streamlit as st

# Configuração da página
st.set_page_config(page_title="FTD Gesso", page_icon="🏗️")

# Estilo para mobile
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 10px; background-color: #25D366; color: white; height: 50px; font-weight: bold; }
    .modelo-card { padding: 10px; border-radius: 10px; border: 1px solid #ddd; margin-bottom: 10px; background-color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏗️ FTD Placas de Gesso")
st.subheader("Catálogo Digital")

# Lista de modelos extraída do seu PDF
modelos = [
    "Wood", "Mosaico Rústico", "Mosaico Liso", "Alpino", "Mini Cullinans", 
    "Quebra Cabeça", "Madrid", "Flor do Oriente", "Dakar", "Rosa dos Ventos", 
    "Trapézio", "Pétalas de Luxo", "Hexágono", "Origami", "Castelo", 
    "Dunas (1, 2, 3 e 4)", "Sienna", "Future", "Lua", "Mini Xadrez"
]

tab1, tab2 = st.tabs(["🖼️ Modelos", "📞 Contato"])

with tab1:
    search = st.text_input("Buscar modelo...", "")
    for m in modelos:
        if search.lower() in m.lower():
            with st.expander(f"💎 {m}"):
                st.write(f"Acabamento impecável em gesso 3D.")
                st.caption("Consulte disponibilidade para instalação.")

with tab2:
    st.write("### Fale Conosco")
    st.link_button("🟢 WhatsApp Principal", "https://wa.me/5521990114851")
    st.link_button("🟢 WhatsApp Vendas 2", "https://wa.me/5521994738653")
    st.link_button("📸 Siga no Instagram", "https://www.instagram.com/ftdplacasdegesso")

st.info("📍 Atendemos Rio de Janeiro e Região.")