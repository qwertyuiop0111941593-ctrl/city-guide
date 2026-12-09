import urllib.parse
import streamlit as st

st.set_page_config(
    page_title="دليلك الشامل في بنها - Dallni | دلني",
    page_icon="📍",
    layout="wide",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800;900&family=Tajawal:wght@400;500;700;800&display=swap');

:root {
    --primary: #2563EB;
    --primary-dark: #1D4ED8;
    --secondary: #0F766E;
    --accent: #F59E0B;
    --bg: #F1F5F9;
    --surface: #FFFFFF;
    --text: #172033;
    --muted: #64748B;
    --border: #E2E8F0;
    --shadow: 0 8px 28px rgba(15, 23, 42, 0.07);
}

html, body, [class*="css"] {
    font-family: 'Cairo', 'Tajawal', sans-serif !important;
    direction: rtl;
    text-align: right;
}

.stApp {
    background:
        radial-gradient(circle at 5% 5%, rgba(37, 99, 235, .07), transparent 28%),
        linear-gradient(135deg, #F8FAFC 0%, #EEF4FF 100%);
    color: var(--text);
}

.block-container {
    max-width: 1280px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: rgba(248, 250, 252, .85);
}

.dallni-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #172554 0%, #1D4ED8 55%, #0F766E 100%);
    color: #FFFFFF;
    padding: 42px 34px;
    border-radius: 28px;
    margin-bottom: 28px;
    box-shadow: 0 18px 45px rgba(30, 64, 175, .20);
    border: 1px solid rgba(255,255,255,.15);
}

.dallni-hero::before {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    border-radius: 50%;
    background: rgba(255,255,255,.07);
    left: -70px;
    top: -110px;
}

.dallni-hero::after {
    content: "";
    position: absolute;
    width: 150px;
    height: 150px;
    border-radius: 50%;
    background: rgba(255,255,255,.06);
    left: 170px;
    bottom: -100px;
}

.dallni-badge {
    display: inline-block;
    position: relative;
    z-index: 1;
    background: rgba(255,255,255,.13);
    border: 1px solid rgba(255,255,255,.25);
    color: #BFDBFE;
    padding: 7px 16px;
    border-radius: 999px;
    font-size: .85rem;
    font-weight: 800;
    margin-bottom: 16px;
    backdrop-filter: blur(8px);
}

.dallni-hero h1 {
    position: relative;
    z-index: 1;
    color: #FFFFFF !important;
    font-size: clamp(1.5rem, 3vw, 2.35rem);
    font-weight: 900;
    margin: 0 0 12px;
    line-height: 1.6;
}

.dallni-hero h1 span {
    color: #FDE68A;
}

.dallni-hero p {
    position: relative;
    z-index: 1;
    color: #DBEAFE;
    font-size: 1rem;
    line-height: 1.9;
    margin: 0;
    max-width: 780px;
}

.dallni-card,
.info-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 22px;
    margin-bottom: 15px;
    box-shadow: var(--shadow);
    transition: transform .2s ease, box-shadow .2s ease, border-color .2s ease;
}

.dallni-card:hover,
.info-box:hover {
    transform: translateY(-3px);
    box-shadow: 0 14px 35px rgba(15, 23, 42, .10);
    border-color: #BFDBFE;
}

.card-header-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 12px;
}

.cat-pill {
    display: inline-block;
    background: #DBEAFE;
    color: #1D4ED8;
    font-size: .78rem;
    font-weight: 800;
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 9px;
}

.cat-pill.gold {
    background: #FEF3C7;
    color: #92400E;
}

.cat-pill.danger {
    background: #FEE2E2;
    color: #B91C1C;
}

.place-name {
    margin: 0 0 5px;
    font-size: 1.12rem;
    font-weight: 900;
    color: #172554;
    line-height: 1.7;
}

.place-sub {
    font-size: .86rem;
    color: var(--muted);
    font-weight: 700;
}

.status-open,
.status-closed {
    font-size: .76rem;
    font-weight: 800;
    padding: 6px 12px;
    border-radius: 999px;
    white-space: nowrap;
}

.status-open {
    background: #DCFCE7;
    color: #15803D;
}

.status-closed {
    background: #FEE2E2;
    color: #B91C1C;
}

.place-desc {
    font-size: .92rem;
    color: #475569;
    margin: 13px 0;
    line-height: 1.9;
}

.phone-strip {
    background: #F8FAFC;
    border: 1px dashed #CBD5E1;
    border-radius: 13px;
    padding: 11px 14px;
    font-size: .88rem;
    font-weight: 800;
    color: #334155;
    margin-bottom: 13px;
    line-height: 1.8;
}

.action-links {
    display: flex;
    flex-wrap: wrap;
    gap: 9px;
}

.d-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 9px 16px;
    border-radius: 11px;
    text-decoration: none !important;
    font-size: .86rem;
    font-weight: 800;
    transition: transform .18s ease, filter .18s ease;
}

.d-btn:hover {
    transform: translateY(-2px);
    filter: brightness(.96);
}

.d-btn-call {
    background: #172554;
    color: #FFFFFF !important;
}

.d-btn-wa {
    background: #16A34A;
    color: #FFFFFF !important;
}

.d-btn-map {
    background: #EFF6FF;
    color: #1D4ED8 !important;
    border: 1px solid #BFDBFE;
}

.info-box {
    padding: 21px;
}

.fare-badge {
    display: inline-block;
    background: #FEF3C7;
    color: #92400E;
    font-size: .82rem;
    font-weight: 900;
    padding: 6px 12px;
    border-radius: 9px;
    margin-top: 10px;
}

.emg-card {
    background: linear-gradient(145deg, #FFF1F2, #FFFFFF);
    border: 1px solid #FECDD3;
    border-right: 5px solid #E11D48;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
    box-shadow: 0 5px 16px rgba(190, 18, 60, .06);
}

.emg-card span {
    display: block;
    font-size: .88rem;
    font-weight: 800;
    color: #9F1239;
    margin-bottom: 4px;
}

.emg-card strong {
    display: block;
    font-size: 1.5rem;
    font-weight: 900;
    color: #BE123C;
    direction: ltr;
    text-align: right;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 9px;
    background: #E8EEF8;
    padding: 8px;
    border-radius: 16px;
    border: 1px solid #DCE5F2;
}

.stTabs [data-baseweb="tab"] {
    height: 48px;
    border-radius: 11px;
    color: #475569;
    font-weight: 800;
    padding: 0 18px;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #1D4ED8 !important;
    box-shadow: 0 3px 12px rgba(15, 23, 42, .08);
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border-color: #CBD5E1 !important;
    background: #FFFFFF !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 2px rgba(37, 99, 235, .12) !important;
}

.stButton > button,
.stFormSubmitButton > button,
.stLinkButton > a {
    border-radius: 12px !important;
    font-family: 'Cairo', 'Tajawal', sans-serif !important;
    font-weight: 800 !important;
    min-height: 45px;
    transition: all .2s ease;
}

.stButton > button,
.stFormSubmitButton > button {
    border: 1px solid #2563EB !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 7px 17px rgba(37, 99, 235, .15);
}

.stLinkButton > a {
    display: flex;
    align-items: center;
    justify-content: center;
}

div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 20px;
    padding: 22px;
    box-shadow: var(--shadow);
}

div[data-testid="stAlert"] {
    border-radius: 13px;
}

hr {
    border-color: #DCE5F2;
}

h1, h2, h3, h4 {
    font-family: 'Cairo', 'Tajawal', sans-serif !important;
    font-weight: 900 !important;
    color: #172554;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem 1rem 2rem;
    }

    .dallni-hero {
        padding: 28px 20px;
        border-radius: 21px;
    }

    .dallni-hero h1 {
        font-size: 1.55rem;
    }

    .dallni-card,
    .info-box {
        padding: 16px;
        border-radius: 16px;
    }

    .card-header-row {
        gap: 7px;
    }

    .stTabs [data-baseweb="tab"] {
        padding: 0 10px;
        font-size: .82rem;
    }
}
</style>
""",
    unsafe_allow_html=True,
)

if "places" not in st.session_state:
    st.session_state.places = [
        {
            "id": 1,
            "name": "كلية الحاسبات والذكاء الاصطناعي - جامعة بنها",
            "category": "كليات جامعة بنها",
            "area": "فريد ندا",
            "is_open": True,
            "phone": "0133229361",
            "whatsapp": "",
            "address": "مجمع الكليات بشارع فريد ندا بجوار كلية التجارة والعلوم، بنها",
            "hours": "8:30 ص - 4:00 م",
            "desc": "مجمع الكليات بشارع فريد ندا بجوار كلية التجارة والعلوم. يشمل شؤون الطلاب والمدرجات والمعامل.",
            "map_url": "https://maps.google.com/?q=Benha+Faculty+of+Computers+and+Artificial+Intelligence",
        },
        {
            "id": 2,
            "name": "مستشفى بنها الجامعي",
            "category": "مستشفيات وصيدليات",
            "area": "حي الفلل",
            "is_open": True,
            "phone": "0133221921",
            "whatsapp": "",
            "address": "حي الفلل، بنها، القليوبية",
            "hours": "24 ساعة",
            "desc": "الاستقبال العام والطوارئ والعيادات الخارجية لخدمة أهالي بنها والقليوبية.",
            "map_url": "https://maps.google.com/?q=Benha+University+Hospital",
        },
        {
            "id": 3,
            "name": "مستشفى بنها العام",
            "category": "مستشفيات وصيدليات",
            "area": "وسط البلد",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "وسط مدينة بنها، القليوبية",
            "hours": "24 ساعة",
            "desc": "مستشفى عام يقدم خدمات الطوارئ والباطنة والجراحة والعيادات التخصصية.",
            "map_url": "https://maps.google.com/?q=Benha+General+Hospital",
        },
        {
            "id": 4,
            "name": "صيدلية خدمة 24 ساعة - المحطة",
            "category": "مستشفيات وصيدليات",
            "area": "وسط البلد",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "ميدان المحطة / وسط البلد، بنها",
            "hours": "24 ساعة",
            "desc": "خدمات دوائية وصرف روشتات ومستلزمات طبية على مدار اليوم.",
            "map_url": "https://maps.google.com/?q=Benha+Station",
        },
        {
            "id": 5,
            "name": "صيدلية بنها الجديدة",
            "category": "مستشفيات وصيدليات",
            "area": "بنها الجديدة",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "بنها الجديدة، بنها",
            "hours": "09:00 صباحاً - 12:00 منتصف الليل",
            "desc": "صيدلية متكاملة لخدمة سكان منطقة بنها الجديدة.",
            "map_url": "https://maps.google.com/?q=New+Benha",
        },
        {
            "id": 6,
            "name": "مطعم كشري ومكرونات - سعد زغلول",
            "category": "مطاعم وكافيهات",
            "area": "وسط البلد",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "شارع سعد زغلول وسط البلد، بنها",
            "hours": "11:00 صباحاً - 12:30 منتصف الليل",
            "desc": "كشري ومكرونات ووجبات سريعة في قلب وسط البلد.",
            "map_url": "https://maps.google.com/?q=Saad+Zaghloul+Benha",
        },
        {
            "id": 7,
            "name": "مطعم بيتزا وفطائر شرقي - فريد ندا",
            "category": "مطاعم وكافيهات",
            "area": "فريد ندا",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "شارع فريد ندا، بنها",
            "hours": "12:00 ظهراً - 01:00 صباحاً",
            "desc": "فطائر شرقية وبيتزا وسندوتشات تناسب الطلاب والعائلات.",
            "map_url": "https://maps.google.com/?q=Farid+Nada+Street+Benha",
        },
        {
            "id": 8,
            "name": "مطعم سوري شاورما وبروست",
            "category": "مطاعم وكافيهات",
            "area": "وسط البلد",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "قرب محطة قطار بنها، وسط البلد",
            "hours": "12:00 ظهراً - 02:00 صباحاً",
            "desc": "شاورما وبروست ووجبات سريعة قريبة من محطة القطار.",
            "map_url": "https://maps.google.com/?q=Benha+Train+Station",
        },
        {
            "id": 9,
            "name": "مطعم أسماك ومأكولات بحرية - الكورنيش",
            "category": "مطاعم وكافيهات",
            "area": "كورنيش النيل",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "كورنيش النيل، بنها",
            "hours": "12:00 ظهراً - 12:00 منتصف الليل",
            "desc": "مأكولات بحرية وأسماك بإطلالة مباشرة على كورنيش النيل.",
            "map_url": "https://maps.google.com/?q=Nile+Corniche+Benha",
        },
        {
            "id": 10,
            "name": "مطعم كبدة ومخ وسجق - أتريب",
            "category": "مطاعم وكافيهات",
            "area": "أتريب",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "منطقة أتريب، بنها",
            "hours": "01:00 ظهراً - 01:00 صباحاً",
            "desc": "كبدة ومخ وسجق ومشويات في منطقة أتريب.",
            "map_url": "https://maps.google.com/?q=Atrib+Benha",
        },
        {
            "id": 11,
            "name": "كافيه ومشروبات - الكورنيش",
            "category": "مطاعم وكافيهات",
            "area": "كورنيش النيل",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "كورنيش النيل بنها",
            "hours": "08:00 صباحاً - 01:00 صباحاً",
            "desc": "مشروبات ساخنة وباردة وجلسات مريحة على الكورنيش.",
            "map_url": "https://maps.google.com/?q=Nile+Corniche+Benha",
        },
        {
            "id": 12,
            "name": "مكتبة وتصوير مستندات - جامعة بنها",
            "category": "خدمات ومرافق",
            "area": "حي الفلل",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "محيط جامعة بنها / حي الفلل",
            "hours": "08:30 صباحاً - 10:00 مساءً",
            "desc": "طباعة وتصوير مستندات وأدوات مكتبية لطلاب الجامعة.",
            "map_url": "https://maps.google.com/?q=Benha+University",
        },
        {
            "id": 13,
            "name": "موقف بنها الرئيسي",
            "category": "مواقف ومواصلات",
            "area": "وسط البلد",
            "is_open": True,
            "phone": "0133230000",
            "whatsapp": "",
            "address": "الموقف الرئيسي، بنها",
            "hours": "24 ساعة",
            "desc": "نقطة انطلاق رئيسية لخطوط السرفيس والمواصلات الداخلية والخارجية.",
            "map_url": "https://maps.google.com/?q=Benha+Bus+Station",
        },
        {
            "id": 14,
            "name": "محطة قطار بنها",
            "category": "مواقف ومواصلات",
            "area": "وسط البلد",
            "is_open": True,
            "phone": "",
            "whatsapp": "",
            "address": "ميدان المحطة، وسط بنها",
            "hours": "24 ساعة",
            "desc": "محطة قطارات رئيسية تربط بنها بالقاهرة والإسكندرية ومدن الدلتا.",
            "map_url": "https://maps.google.com/?q=Benha+Railway+Station",
        },
    ]


@st.dialog("تفاصيل المكان")
def show_place_details(place):
    st.subheader(place["name"])
    st.caption(f"التصنيف: {place.get('category', '')} | المنطقة: بنها - {place.get('area', '')}")
    st.divider()
    st.write(f"**نبذة:** {place.get('desc') or 'لا يوجد وصف إضافي.'}")
    st.write(f"**العنوان:** {place.get('address') or 'غير محدد'}")
    st.write(f"**مواعيد العمل:** {place.get('hours') or 'غير محدد'}")

    phone = (place.get("phone") or "").strip()
    wa_raw = (place.get("whatsapp") or phone).strip()
    wa_digits = "".join(ch for ch in wa_raw if ch.isdigit())
    wa_clean = f"2{wa_digits.lstrip('0')}" if wa_digits.startswith("0") else wa_digits

    st.write(f"**رقم الهاتف:** {phone or 'غير متوفر'}")

    col1, col2, col3 = st.columns(3)
    with col1:
        if phone:
            st.link_button("📞 اتصال", f"tel:{phone}", use_container_width=True)
        else:
            st.button("لا يوجد رقم", disabled=True, use_container_width=True, key=f"dlg_call_{place['id']}")
    with col2:
        if wa_clean:
            st.link_button("💬 واتساب", f"https://wa.me/{wa_clean}", use_container_width=True)
        else:
            st.button("غير متاح", disabled=True, use_container_width=True, key=f"dlg_wa_{place['id']}")
    with col3:
        map_link = place.get("map_url") or f"https://maps.google.com/?q={urllib.parse.quote(place['name'] + ' بنها')}"
        st.link_button("🗺️ الخريطة", map_link, use_container_width=True)


st.markdown(
    """
<div class="dallni-hero">
    <div class="dallni-badge">نسخة مدينة بنها - القليوبية</div>
    <h1>كل أماكن وأرقام بنها في مكان واحد - <span>DALLNI</span> دلني</h1>
    <p>ابحث فورًا عن المطاعم، الكافيهات، المستشفيات، كليات جامعة بنها، خطوط الموقف، وأرقام الطوارئ بسهولة.</p>
</div>
""",
    unsafe_allow_html=True,
)

tab_dir, tab_info, tab_add = st.tabs(
    ["📍 الدليل الشامل", "🚌 المواصلات والطوارئ", "➕ أضف مكانك"]
)

with tab_dir:
    c_search, c_area, c_cat = st.columns([2.2, 1.3, 1.3])
    with c_search:
        search_query = st.text_input(
            "ابحث بالاسم أو الخدمة أو المنطقة",
            placeholder="مثال: مستشفى، مطعم، موقف، الكورنيش...",
        ).strip()
    with c_area:
        areas_list = ["الكل"] + sorted(
            {p.get("area") for p in st.session_state.places if p.get("area")}
        )
        selected_area = st.selectbox("المنطقة في بنها", areas_list)
    with c_cat:
        categories_list = [
            "الكل",
            "مطاعم وكافيهات",
            "مستشفيات وصيدليات",
            "كليات جامعة بنها",
            "مواقف ومواصلات",
            "خدمات ومرافق",
        ]
        for p in st.session_state.places:
            if p.get("category") and p["category"] not in categories_list:
                categories_list.append(p["category"])
        selected_cat = st.selectbox("التصنيف", categories_list)

    c_open, c_count = st.columns([1.2, 2.8])
    with c_open:
        only_open = st.toggle("مفتوح الآن فقط")

    filtered_places = []
    for p in st.session_state.places:
        q = search_query.lower()
        haystack = (
            f"{p.get('name', '')} {p.get('category', '')} {p.get('area', '')} "
            f"{p.get('desc', '')} {p.get('address', '')}"
        ).lower()
        if q and q not in haystack:
            continue
        if selected_area != "الكل" and p.get("area") != selected_area:
            continue
        if selected_cat != "الكل" and p.get("category") != selected_cat:
            continue
        if only_open and not p.get("is_open", True):
            continue
        filtered_places.append(p)

    with c_count:
        st.markdown(
            f"<div style='padding-top: 8px; font-weight: 700; color: #0F766E;'>عدد النتائج: {len(filtered_places)} مكان</div>",
            unsafe_allow_html=True,
        )

    st.divider()

    if not filtered_places:
        st.info("لم نجد نتائج مطابقة لبحثك. جرب تغيير التصنيف أو المنطقة أو أضف المكان من تبويب (أضف مكانك).")
    else:
        cols = st.columns(2)
        for idx, place in enumerate(filtered_places):
            with cols[idx % 2]:
                cat_name = place.get("category") or "خدمات"
                if "مستشفيات" in cat_name or "صيدليات" in cat_name:
                    pill_cls = "cat-pill danger"
                elif "مواقف" in cat_name or "مواصلات" in cat_name:
                    pill_cls = "cat-pill gold"
                else:
                    pill_cls = "cat-pill"

                is_open = place.get("is_open", True)
                status_badge = (
                    '<span class="status-open">مفتوح الآن</span>'
                    if is_open
                    else '<span class="status-closed">مغلق</span>'
                )

                phone = (place.get("phone") or "").strip()
                wa_raw = (place.get("whatsapp") or phone).strip()
                wa_digits = "".join(ch for ch in wa_raw if ch.isdigit())
                wa_clean = f"2{wa_digits.lstrip('0')}" if wa_digits.startswith("0") else wa_digits

                phone_line = f"📞 {phone}" if phone else "📞 الرقم غير مضاف بعد"
                hours_line = f"🕒 {place.get('hours') or 'غير محدد'}"
                desc_line = place.get("desc") or place.get("address") or ""

                links_html = ""
                if phone:
                    links_html += f'<a href="tel:{phone}" class="d-btn d-btn-call">📞 اتصال</a>'
                if wa_clean:
                    links_html += f'<a href="https://wa.me/{wa_clean}" target="_blank" class="d-btn d-btn-wa">💬 واتساب</a>'
                map_link = place.get("map_url") or f"https://maps.google.com/?q={urllib.parse.quote(place['name'] + ' بنها')}"
                links_html += f'<a href="{map_link}" target="_blank" class="d-btn d-btn-map">🗺️ الخريطة</a>'

                st.markdown(
                    f"""
<div class="dallni-card">
    <div class="card-header-row">
        <div>
            <span class="{pill_cls}">{cat_name}</span>
            <h4 class="place-name">{place['name']}</h4>
            <div class="place-sub">بنها - {place.get('area', '')}</div>
        </div>
        {status_badge}
    </div>
    <p class="place-desc">{desc_line}</p>
    <div class="phone-strip">{phone_line} &nbsp;|&nbsp; {hours_line}</div>
    <div class="action-links">{links_html}</div>
</div>
""",
                    unsafe_allow_html=True,
                )

                if st.button(f"عرض التفاصيل الكاملة - {place['name']}", key=f"details_btn_{place['id']}"):
                    show_place_details(place)

with tab_info:
    col_t, col_e = st.columns(2)
    with col_t:
        st.subheader("🚌 خطوط السرفيس والمواقف في بنها")
        routes = [
            {
                "from": "الموقف العمومي الجديد (الزراعة)",
                "to": "القاهرة والدلتا",
                "stops": "خطوط القاهرة (عبود / المؤسسة) - طنطا - الزقازيق - المنصورة - شبين الكوم",
                "fare": "موقف رئيسي",
            },
            {
                "from": "المحطة",
                "to": "الفلل والجامعة",
                "stops": "شارع فريد ندا - مجمع الكليات - مستشفى الجامعة",
                "fare": "سرفيس داخلي",
            },
            {
                "from": "الموقف الرئيسي",
                "to": "وسط البلد",
                "stops": "شارع المحطة - ميدان الساعة - البنك الأهلي",
                "fare": "5 جنيه",
            },
            {
                "from": "حي الزهور",
                "to": "المنطقة الصناعية",
                "stops": "المدرسة الثانوية - المستشفى العام - الكوبري",
                "fare": "6 جنيه",
            },
        ]
        for r in routes:
            st.markdown(
                f"""
<div class="info-box">
    <div style="font-size: 0.85rem; color: #64748B; font-weight: 700;">من: {r['from']}</div>
    <h4 style="margin: 0 0 6px 0; color: #0F172A; font-weight: 800;">إلى: {r['to']}</h4>
    <p style="margin: 0; font-size: 0.9rem; color: #475569;"><b>المسار:</b> {r['stops']}</p>
    <span class="fare-badge">{r['fare']}</span>
</div>
""",
                unsafe_allow_html=True,
            )

    with col_e:
        st.subheader("🚨 أرقام الطوارئ والخدمات العاجلة")
        emergencies = [
            ("الإسعاف الرئيسي", "123"),
            ("شرطة النجدة", "122"),
            ("المطافئ والحماية المدنية", "180"),
            ("طوارئ كهرباء القليوبية", "121"),
            ("طوارئ مياه الشرب", "125"),
            ("طوارئ الغاز الطبيعي", "129"),
        ]
        e_col1, e_col2 = st.columns(2)
        for i, (label, num) in enumerate(emergencies):
            with (e_col1 if i % 2 == 0 else e_col2):
                st.markdown(
                    f"""
<div class="emg-card">
    <span>{label}</span>
    <strong>{num}</strong>
</div>
""",
                    unsafe_allow_html=True,
                )
                st.link_button(f"📞 اتصال {num}", f"tel:{num}", use_container_width=True, key=f"emg_{num}")

with tab_add:
    st.subheader("➕ أضف مكانًا جديدًا لدليل بنها")
    with st.form("add_place_form", clear_on_submit=True):
        new_name = st.text_input(
            "اسم المكان أو الخدمة *",
            placeholder="مثال: مطعم البركة / صيدلية الشفاء",
        )
        col_a, col_b = st.columns(2)
        with col_a:
            new_cat = st.selectbox(
                "التصنيف *",
                [
                    "مطاعم وكافيهات",
                    "مستشفيات وصيدليات",
                    "كليات جامعة بنها",
                    "مواقف ومواصلات",
                    "خدمات ومرافق",
                ],
            )
        with col_b:
            new_area = st.text_input(
                "المنطقة في بنها *",
                placeholder="مثال: الفلل، فريد ندا، وسط البلد",
            )
        col_c, col_d = st.columns(2)
        with col_c:
            new_phone = st.text_input(
                "رقم الهاتف أو الدليفري *",
                placeholder="مثال: 010XXXXXXXX",
            )
        with col_d:
            new_hours = st.text_input(
                "مواعيد العمل",
                placeholder="مثال: 9:00 ص - 12:00 م",
            )
        new_desc = st.text_area(
            "وصف مختصر والعنوان التفصيلي",
            placeholder="مثال: بجوار بوابة الكلية - متاح دليفري",
        )
        new_is_open = st.checkbox("مفتوح الآن", value=True)

        submitted = st.form_submit_button("حفظ ونشر في الدليل")
        if submitted:
            clean_name = new_name.strip()
            clean_area = new_area.strip()
            clean_phone = new_phone.strip()
            if not clean_name or not clean_area or not clean_phone:
                st.error("يرجى ملء الحقول الأساسية (الاسم، المنطقة، رقم الهاتف)!")
            else:
                digits = "".join(ch for ch in clean_phone if ch.isdigit())
                wa_num = f"2{digits.lstrip('0')}" if digits.startswith("0") else digits
                next_id = max((p.get("id", 0) for p in st.session_state.places), default=0) + 1
                st.session_state.places.insert(
                    0,
                    {
                        "id": next_id,
                        "name": clean_name,
                        "category": new_cat,
                        "area": clean_area,
                        "is_open": new_is_open,
                        "phone": clean_phone,
                        "whatsapp": wa_num,
                        "address": new_desc.strip() or f"{clean_area}، بنها",
                        "hours": new_hours.strip() or "مواعيد العمل الرسمية",
                        "desc": new_desc.strip() or f"خدمة في منطقة {clean_area} بمدينة بنها.",
                        "map_url": f"https://maps.google.com/?q={urllib.parse.quote(clean_name + ' بنها')}",
                    },
                )
                st.success("تمت إضافة المكان للدليل بنجاح! افتح تبويب (الدليل الشامل) لمشاهدته.")
