import streamlit as st
import math

def zaokruzi_staklo_nadolu(broj):
    ostatok = broj % 10
    if ostatok < 5:
        return int((broj // 10) * 10)
    else:
        return int((broj // 10) * 10 + 5)

# Поставување на изгледот на страницата
st.set_page_config(page_title="PVC Dograma - Klausman", layout="centered")

st.title("🪟 ПРЕСМЕТКА ЗА ПВЦ ДОГРАМА")
st.subheader("Профил: Клаусман (5-коморен)")
st.write("---")

# 1. ОСНОВНИ ПОДАТОЦИ ЗА НАЛОГОТ
col1, col2 = st.columns(2)
with col1:
    musterija = st.text_input("Име на муштерија:", value="Suzana")
with col2:
    lokacija = st.text_input("Локација / Објект:", value="Maca")

# Користиме сесија во Streamlit за да ги зачувуваме позициите
if "pozicii" not in st.session_state:
    st.session_state.pozicii = []

st.write("### ➕ Додади нова позиција")

# Избор на тип на прозорец со јасни копчиња
tip = st.radio("Каков е прозорецот?", ["Единечен (WC / Обичен / Врата)", "Со Т-стуб (двокрилен)"])

col3, col4 = st.columns(2)
with col3:
    sirina_kasa = st.number_input("Вкупна ШИРИНА од терен (mm):", min_value=100, max_value=5000, value=1576, step=1)
with col4:
    visina_kasa = st.number_input("Вкупна ВИСИНА од терен (mm):", min_value=100, max_value=5000, value=1336, step=1)

otvaranje = st.selectbox("Како се отвара?", ["лево", "десно", "кипа", "лево-кипа", "десно-кипа", "ФИКС"])

if st.button("💾 ЗАЧУВАЈ ПОЗИЦИЈА"):
    # СИМБОЛ ЗА ОТВАРАЊЕ
    simbol = ""
    if "лево" in otvaranje and "кипа" in otvaranje: simbol = "> X"
    elif "десно" in otvaranje and "кипа" in otvaranje: simbol = "< X"
    elif "лево" in otvaranje: simbol = ">"
    elif "десно" in otvaranje: simbol = "<"
    elif "кипа" in otvaranje: simbol = "X"
    else: simbol = "ФИКС"

    # МАТЕМАТИКА
    vnatresna_sirina = sirina_kasa - 96
    vnatresna_visina = visina_kasa - 96
    
    kasa_kroenje_visina = int(math.floor(vnatresna_visina + 6))
    kasa_kroenje_sirina = int(math.floor(vnatresna_sirina + 6))
    
    kasa_pasi = [f"{kasa_kroenje_visina}-2", f"{kasa_kroenje_sirina}-2"]
    
    if tip == "Со Т-стуб (двокрилен)":
        cist_otvor_sirina = math.floor((vnatresna_sirina - 43) / 2)
        sirina_krilo = int(cist_otvor_sirina + 23)
        visina_krilo = int(math.floor(vnatresna_visina + 23))
        centar_stub = int(math.floor(vnatresna_sirina / 2))
        
        krila_pasi = [f"{visina_krilo}-4", f"{sirina_krilo}-4"]
        
        staklo_v = zaokruzi_staklo_nadolu(visina_krilo - 135)
        staklo_s = zaokruzi_staklo_nadolu(sirina_krilo - 135)
        staklo_pasi = [f"{staklo_v} x {staklo_s}-2"]
        info = f"Т-стуб на центар: {centar_stub} mm"
    else:
        sirina_krilo = int(math.floor(vnatresna_sirina + 23))
        visina_krilo = int(math.floor(vnatresna_visina + 23))
        
        krila_pasi = [f"{visina_krilo}-2", f"{sirina_krilo}-2"]
        
        staklo_v = zaokruzi_staklo_nadolu(visina_krilo - 135)
        staklo_s = zaokruzi_staklo_nadolu(sirina_krilo - 135)
        staklo_pasi = [f"{staklo_v} x {staklo_s}-1"]
        info = "Еднокрилен"

    # Додавање во листата
    st.session_state.pozicii.append({
        "br": len(st.session_state.pozicii) + 1,
        "teren": f"{int(sirina_kasa)} x {int(visina_kasa)}",
        "simbol": simbol,
        "info": info,
        "kasa": kasa_pasi,
        "krila": krila_pasi,
        "staklo": staklo_pasi
    })
    st.success(f"Позиција бр. {len(st.session_state.pozicii)} е успешно додадена!")

# БРИШЕЊЕ НА СИТЕ ПОДОТОЦИ
if st.session_state.pozicii:
    if st.button("🗑️ ИСПРАЗНИ ЈА ЦЕЛАТА ЛИСТА"):
        st.session_state.pozicii = []
        st.rerun()

# ========================================================
# ПРИКАЖУВАЊЕ НА ФИНАЛНИОТ ЛИСТ ЗА КРОЕЊЕ
# ========================================================
if st.session_state.pozicii:
    st.write("---")
    st.markdown(f"## 📋 СПЕЦИФИКАЦИЈА ЗА: {musterija.upper()} ({lokacija.upper()})")
    
    st.write("### 📍 Внесени позиции:")
    for p in st.session_state.pozicii:
        st.info(f"**Поз {p['br']}:** {p['teren']} mm | Ознака: `[{p['simbol']}]` | {p['info']}")
        
    st.write("### 🛠️ ЛИСТА ЗА КРОЕЊЕ")
    
    # КАСИ
    st.markdown("**каса:**")
    sve_kase = []
    for p in st.session_state.pozicii:
        sve_kase.extend(p['kasa'])
    st.code("\n".join(sve_kase), language="text")
    
    # КРИЛА
    st.markdown("**крила:**")
    sva_krila = []
    for p in st.session_state.pozicii:
        sva_krila.extend(p['krila'])
    st.code("\n".join(sva_krila), language="text")
    
    # СТАКЛА
    st.write("### 💎 СТАКЛО")
    sva_stakla = []
    for p in st.session_state.pozicii:
        sva_stakla.extend(p['staklo'])
    st.code("\n".join(sva_stakla), language="text")
