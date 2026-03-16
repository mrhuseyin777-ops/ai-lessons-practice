import time
import streamlit as st
from core import build_itinerary, export_itinerary_txt, get_hidden_gems_gemini, demo_places

st.set_page_config(page_title="Kayak-style Travel", page_icon="🧳", layout="wide")

# ---------------- THEME (Kayak-like light) ----------------
KAYAK_ORANGE = "#FF6900"
BG = "#FFFFFF"
SOFT_BG = "#F5F7FB"
TEXT = "#0F172A"
MUTED = "#64748B"
BORDER = "#E6EAF2"
SHADOW = "0 12px 30px rgba(15, 23, 42, 0.08)"

# nice travel background but still readable
BG_URL = "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?auto=format&fit=crop&w=2400&q=80"

st.markdown(f"""
<style>
  header[data-testid="stHeader"] {{ display:none; }}
  div[data-testid="stToolbar"] {{ display:none; }}

  .stApp {{
    background:
      linear-gradient(rgba(255,255,255,0.90), rgba(255,255,255,0.90)),
      url("{BG_URL}") center/cover fixed no-repeat;
    color:{TEXT};
  }}

  .block-container {{ max-width:1200px; padding-top:0.8rem; }}
  section[data-testid="stSidebar"] {{ display:none; }}

  .nav {{
    background:{BG};
    border:1px solid {BORDER};
    border-radius:16px;
    padding:12px 16px;
    display:flex; justify-content:space-between; align-items:center;
    box-shadow:{SHADOW};
  }}
  .brand {{ display:flex; gap:10px; align-items:center; font-weight:900; }}
  .logo {{
    width:38px; height:38px; border-radius:12px;
    background:{KAYAK_ORANGE}; display:flex; align-items:center; justify-content:center;
    color:#111827; font-weight:900;
  }}
  .menu {{
    display:flex; gap:8px; flex-wrap:wrap; justify-content:flex-end;
    max-width:70%; color:{MUTED}; font-size:12px;
  }}
  .pill {{
    padding:5px 9px; border-radius:999px;
    border:1px solid {BORDER}; background:{SOFT_BG}; white-space:nowrap;
  }}
  @media (max-width: 1100px) {{
    .menu .pill:nth-child(n+4) {{ display:none; }}
    .menu {{ max-width:50%; }}
  }}

  .hero {{
    margin-top:14px;
    border-radius:22px;
    padding:24px 22px;
    background:linear-gradient(135deg, #FFF3EA, #FFFFFF 55%, #EEF5FF);
    border:1px solid {BORDER};
    box-shadow:{SHADOW};
  }}
  .hero h1 {{ margin:0; font-size:44px; letter-spacing:-0.6px; line-height:1.05; }}
  .hero p {{ margin:10px 0 0 0; color:{MUTED}; font-size:16px; }}

  .panel {{
    margin-top:16px;
    border-radius:22px;
    padding:16px;
    background:{SOFT_BG};
    border:1px solid {BORDER};
    box-shadow:{SHADOW};
  }}

  .card {{
    background:{BG};
    border:1px solid {BORDER};
    border-radius:18px;
    padding:16px;
    box-shadow:{SHADOW};
  }}

  .stButton>button {{
    border-radius:14px !important;
    padding:0.72rem 1.05rem !important;
    font-weight:900 !important;
  }}
  .stButton>button[kind="primary"] {{
    background:{KAYAK_ORANGE} !important;
    border:0 !important;
    color:#111827 !important;
  }}

  details {{
    border-radius:14px !important;
    border:1px solid {BORDER} !important;
    background:{BG} !important;
    padding:8px 12px !important;
  }}
  details summary {{ font-weight:900 !important; }}

  .result-card {{
    border:1px solid {BORDER};
    border-radius:16px;
    padding:14px;
    background:{BG};
    box-shadow:0 8px 24px rgba(15,23,42,0.06);
    margin-bottom:10px;
  }}
  .badge {{
    display:inline-block;
    padding:4px 8px;
    border-radius:999px;
    background:{SOFT_BG};
    border:1px solid {BORDER};
    color:{MUTED};
    font-size:12px;
    margin-right:6px;
  }}
</style>
""", unsafe_allow_html=True)

# ---------------- NAVBAR ----------------
st.markdown(f"""
<div class="nav">
  <div class="brand">
    <div class="logo">K</div>
    <div>
      <div style="font-size:16px; line-height:1;">Kayak-style Travel</div>
      <div style="font-size:12px; color:{MUTED};">MVP (Streamlit)</div>
    </div>
  </div>
  <div class="menu">
    <div class="pill">Haqqımızda</div>
    <div class="pill">Xidmətlər</div>
    <div class="pill">AZN</div>
    <div class="pill">AZ</div>
    <div class="pill">Daxil ol</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
  <h1>Səyahəti planla — nəticələri gör.</h1>
  <p>Plan (core) + demo Otel/Uçuş nəticələri + AI məsləhətləri (avtomatik).</p>
</div>
""", unsafe_allow_html=True)

# ---------------- Session ----------------
if "ai_cache" not in st.session_state:
    st.session_state["ai_cache"] = {}
if "last_ai_city" not in st.session_state:
    st.session_state["last_ai_city"] = ""
if "plan" not in st.session_state:
    st.session_state["plan"] = None

# ---------------- Panel: Tabs ----------------
st.markdown('<div class="panel">', unsafe_allow_html=True)
tabs = st.tabs(["🗓️ Plan", "🏨 Otel", "✈️ Uçuş", "🧳 Paket", "🚗 Transfer"])

# Common inputs (Kayak like)
c1, c2, c3, c4 = st.columns([2, 2, 1, 1])
with c1:
    city = st.text_input("Haraya (Şəhər)", value="Bakı")
with c2:
    from_city = st.text_input("Haradan", value="Bakı")
with c3:
    days = st.number_input("Gün sayı", min_value=1, max_value=14, value=3, step=1)
with c4:
    max_hours = st.selectbox("Saat limiti", [8, 7, 6, 9, 10], index=0)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Tab: PLAN (core) ----------------
with tabs[0]:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📅 Plan generator (core şərtlər)")
    run_plan = st.button("Planı yarat ✅", type="primary")

    if run_plan:
        with st.spinner("Marşrut qurulur..."):
            time.sleep(0.4)
            st.session_state["plan"] = build_itinerary(city, int(days), demo_places(city), max_hours_per_day=int(max_hours))
        st.success("Plan yaradıldı!")

    if st.session_state["plan"]:
        for day_key, items in st.session_state["plan"].items():
            with st.expander(day_key, expanded=False):
                if not items:
                    st.write("Boş gün.")
                else:
                    for it in items:
                        st.write(f"✅ {it}")

        if st.button("itinerary.txt-ə ixrac et"):
            export_itinerary_txt(city, int(days), st.session_state["plan"], path="itinerary.txt")
            st.success("✅ itinerary.txt yaradıldı.")
    else:
        st.info("Plan yaratmaq üçün düyməni bas.")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Demo data for Hotels/Flights ----------------
def demo_hotels(city_name: str):
    return [
        {"name": f"{city_name} Central Hotel", "price": 78, "rating": 8.4, "tag": "Mərkəz"},
        {"name": f"{city_name} Boutique Stay", "price": 55, "rating": 8.0, "tag": "Boutique"},
        {"name": f"{city_name} Family Apartments", "price": 62, "rating": 8.2, "tag": "Ailə"},
    ]

def demo_flights(frm: str, to: str):
    return [
        {"route": f"{frm} → {to}", "price": 120, "duration": "2s 10d", "tag": "Direct"},
        {"route": f"{frm} → {to}", "price": 95, "duration": "4s 05d", "tag": "1 stop"},
        {"route": f"{frm} → {to}", "price": 140, "duration": "2s 40d", "tag": "Fast"},
    ]

# ---------------- Tab: HOTEL ----------------
with tabs[1]:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🏨 Otel nəticələri (demo)")
    sort_h = st.selectbox("Sort", ["Ən ucuz", "Ən yüksək reytinq"], index=0)

    hotels = demo_hotels(city)
    if sort_h == "Ən ucuz":
        hotels = sorted(hotels, key=lambda x: x["price"])
    else:
        hotels = sorted(hotels, key=lambda x: x["rating"], reverse=True)

    for h in hotels:
        st.markdown(
            f"<div class='result-card'>"
            f"<div style='font-weight:900; font-size:16px;'>{h['name']}</div>"
            f"<div style='margin-top:6px;'>"
            f"<span class='badge'>⭐ {h['rating']}</span>"
            f"<span class='badge'>{h['tag']}</span>"
            f"<span class='badge'>${h['price']}/gecə</span>"
            f"</div>"
            f"</div>",
            unsafe_allow_html=True
        )
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Tab: FLIGHT ----------------
with tabs[2]:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### ✈️ Uçuş nəticələri (demo)")
    flights = demo_flights(from_city, city)
    for f in flights:
        st.markdown(
            f"<div class='result-card'>"
            f"<div style='font-weight:900; font-size:16px;'>{f['route']}</div>"
            f"<div style='margin-top:6px;'>"
            f"<span class='badge'>{f['tag']}</span>"
            f"<span class='badge'>⏱ {f['duration']}</span>"
            f"<span class='badge'>${f['price']}</span>"
            f"</div>"
            f"</div>",
            unsafe_allow_html=True
        )
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Tab: Package/Transfer placeholders ----------------
with tabs[3]:
    st.info("Paket tabı MVP-dir. İstəsən burada demo paket kartları əlavə edək.")
with tabs[4]:
    st.info("Transfer tabı MVP-dir. İstəsən burada demo transfer kartları əlavə edək.")

# ---------------- AI Auto panel (always visible) ----------------
st.markdown("<div style='height:18px;'></div>", unsafe_allow_html=True)
colL, colR = st.columns([2, 1], gap="large")

with colR:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🤖 AI Məsləhətləri (Auto)")
    st.caption("API key yaz → şəhər dəyişəndə özü 3 gizli məkan gətirsin.")

    st.text_input("GEMINI API Key", type="password", key="api_key")
    api_key = (st.session_state.get("api_key") or "").strip()

    city_norm = (city or "").strip().lower()

    def fetch_ai(city_for_ai: str) -> str:
        for attempt in range(4):
            try:
                return get_hidden_gems_gemini(city_for_ai, api_key) or ""
            except Exception as e:
                msg = str(e)
                if "503" in msg or "UNAVAILABLE" in msg:
                    time.sleep(2 ** attempt)
                    continue
                raise
        return "Hazırda model yüklənib (503). Bir az sonra yenidən yoxla."

    if api_key and city_norm:
        if city_norm != st.session_state["last_ai_city"]:
            st.session_state["last_ai_city"] = city_norm
            if city_norm not in st.session_state["ai_cache"]:
                with st.spinner(f"AI məlumat gətirir: {city} ..."):
                    try:
                        st.session_state["ai_cache"][city_norm] = fetch_ai(city)
                    except Exception as e:
                        st.session_state["ai_cache"][city_norm] = f"Xəta: {e}"

        st.info(st.session_state["ai_cache"].get(city_norm, ""))
    else:
        st.info("AI üçün API key daxil et.")
    st.markdown("</div>", unsafe_allow_html=True)

with colL:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### ✅ MVP nə edir?")
    st.write("- Plan tabında core məntiq işləyir (if/else, while, dict, set).")
    st.write("- Otel/Uçuş tablarında demo nəticələr kartlarla göstərilir.")
    st.write("- AI tabı avtomatik şəhərə görə gizli məkanlar verir.")
    st.write("- TXT export işləyir.")
    st.markdown("</div>", unsafe_allow_html=True)