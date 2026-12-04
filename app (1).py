import urllib.parse
import streamlit as st

st.set_page_config(
    page_title="دَلّني | Dallni - دليلك الشامل في بنها",
    page_icon="🧭",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Tajawal:wght@400;500;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Cairo', 'Tajawal', sans-serif !important;
        direction: rtl;
        text-align: right;
    }

    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    .dallni-hero {
        background: radial-gradient(circle at top left, #134E4A 0%, #0F172A 68%);
        color: #FFFFFF;
        padding: 34px 26px;
        border-radius: 22px;
        margin-bottom: 20px;
        box-shadow: 0 16px 32px -12px rgba(15, 23, 42, 0.25);
    }

    .dallni-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.22);
        color: #99F6E4;
        padding: 5px 14px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .dallni-hero h1 {
        color: #FFFFFF !important;
        font-size: 2rem;
        font-weight: 900;
        margin: 0 0 8px 0;
        line-height: 1.25;
    }

    .dallni-hero h1 span {
        color: #F59E0B;
    }

    .dallni-hero p {
        color: #CBD5E1;
        font-size: 1rem;
        margin: 0;
        max-width: 720px;
    }

    .dallni-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        padding: 18px;
        margin-bottom: 10px;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
    }

    .card-header-row {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 10px;
        margin-bottom: 8px;
    }

    .cat-pill {
        display: inline-block;
        background: #CCFBF1;
        color: #0F766E;
        font-size: 0.75rem;
        font-weight: 800;
        padding: 3px 10px;
        border-radius: 8px;
        margin-bottom: 6px;
    }

    .cat-pill.gold {
        background: #FEF3C7;
        color: #B45309;
    }

    .cat-pill.danger {
        background: #FEE2E2;
        color: #B91C1C;
    }

    .place-name {
        margin: 0 0 4px 0;
        font-size: 1.1rem;
        font-weight: 800;
        color: #0F172A;
    }

    .place-sub {
        font-size: 0.84rem;
        color: #64748B;
        font-weight: 600;
    }

    .status-open {
        background: #DCFCE7;
        color: #15803D;
        font-size: 0.75rem;
        font-weight: 800;
        padding: 4px 10px;
        border-radius: 999px;
        white-space: nowrap;
    }

    .status-closed {
        background: #FEE2E2;
        color: #B91C1C;
        font-size: 0.75rem;
        font-weight: 800;
        padding: 4px 10px;
        border-radius: 999px;
        white-space: nowrap;
    }

    .place-desc {
        font-size: 0.9rem;
        color: #475569;
        margin: 10px 0 12px 0;
        line-height: 1.55;
    }

    .phone-strip {
        background: #F8FAFC;
        border: 1px dashed #CBD5E1;
        border-radius: 11px;
        padding: 8px 12px;
        font-size: 0.88rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 10px;
    }

    .action-links {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }

    .d-btn {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 8px 14px;
        border-radius: 10px;
        text-decoration: none !important;
        font-size: 0.85rem;
        font-weight: 700;
    }

    .d-btn-call {
        background: #0F172A;
        color: #FFFFFF !important;
    }

    .d-btn-wa {
        background: #16A34A;
        color: #FFFFFF !important;
    }

    .d-btn-map {
        background: #F1F5F9;
        color: #0F172A !important;
        border: 1px solid #CBD5E1;
    }

    .info-box {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        padding: 18px;
        margin-bottom: 14px;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
    }

    .fare-badge {
        display: inline-block;
        background: #FEF3C7;
        color: #92400E;
        font-size: 0.8rem;
        font-weight: 800;
        padding: 4px 10px;
        border-radius: 8px;
        margin-top: 6px;
    }

    .emg-card {
        background: #FFF1F2;
        border: 1px solid #FECDD3;
        border-radius: 14px;
        padding: 14px;
        margin-bottom: 10px;
    }

    .emg-card span {
        display: block;
        font-size: 0.85rem;
        font-weight: 700;
        color: #9F1239;
    }

    .emg-card strong {
        display: block;
        font-size: 1.35rem;
        font-weight: 900;
        color: #BE123C;
    }

    .stButton > button {
        border-radius: 11px;
        font-weight: 700;
        min-height: 44px;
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
            "address": "شارع سعد زغلول، وسط البلد، بنها",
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
            "name": "مطعم سوري (شاورما وبروست)",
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
            "address": "كورنيش النيل، بنها",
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
    st.caption(f"التصنيف: {place['category']} | المنطقة: بنها - {place['area']}")
    st.divider()
    st.write(f"📝 **نبذة:** {place.get('desc') or 'لا يوجد وصف إضافي.'}")
    st.write(f"📍 **العنوان:** {place.get('address') or 'غير محدد'}")
    st.write(f"🕒 **مواعيد العمل:** {place.get('hours') or 'غير محدد'}")

    phone = (place.get("phone") or "").strip()
    wa_raw = (place.get("whatsapp") or phone).strip()
    wa_digits = "".join(ch for ch in wa_raw if ch.isdigit())
    wa_clean = f"2{wa_digits.lstrip('0')}" if wa_digits.startswith("0") else wa_digits

    st.write(f"📞 **رقم الهاتف:** `{phone or 'غير متوفر'}`")

    col1, col2, col3 = st.columns(3)
    with col1:
        if phone:
            st.link_button("📞 اتصال", f"tel:{phone}", use_container_width=True)
        else:
            st.button("📞 لا يوجد رقم", disabled=True, use_container_width=True, key=f"dlg_call_{place['id']}")
    with col2:
        if wa_clean:
            st.link_button("💬 واتساب", f"https://wa.me/{wa_clean}", use_container_width=True)
        else:
            st.button("💬 غير متاح", disabled=True, use_container_width=True, key=f"dlg_wa_{place['id']}")
    with col3:
        map_link = place.get("map_url") or f"https://maps.google.com/?q={urllib.parse.quote(place['name'] + ' بنها')}"
        st.link_button("🗺️ الخريطة", map_link, use_container_width=True)


st.markdown(
    """
    <div class="dallni-hero">
        <div class="dallni-badge">📍 نسخة مدينة بنها — القليوبية</div>
        <h1>دَلّني <span>DALLNI</span> — كل أماكن وأرقام بنها في مكان واحد</h1>
        <p>ابحث فورًا عن المطاعم، الكافيهات، المستشفيات، كليات جامعة بنها، خطوط الموقف، وأرقام الطوارئ بسهولة.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_dir, tab_info, tab_add = st.tabs(
    ["🧭 الدليل الشامل", "🚐 المواصلات والطوارئ", "➕ أضف مكانك"]
)

with tab_dir:
    c_search, c_area, c_cat = st.columns([2.2, 1.3, 1.3])
    with c_search:
        search_query = st.text_input(
            "ابحث بالاسم أو الخدمة أو المنطقة",
            placeholder="مثال: مستشفى، مطعم، موقف، الكورنيش...",
        ).strip()
    with c_area:
        areas_list = ["الكل"] + sorted({p["area"] for p in st.session_state.places if p.get("area")})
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
        haystack = f"{p.get('name', '')} {p.get('category', '')} {p.get('area', '')} {p.get('desc', '')} {p.get('address', '')}".lower()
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
        st.info("😕 لم نجد نتائج مطابقة لبحثك. جرب تغيير التصنيف أو المنطقة أو أضف المكان من تبويب (أضف مكانك).")
    else:
        cols = st.columns(2)
        for idx, place in enumerate(filtered_places):
            with cols[idx % 2]:
                cat_name = place.get("category", "خدمات")
                if "مستشفيات" in cat_name or "صيدليات" in cat_name:
                    pill_cls = "cat-pill danger"
                elif "مواقف" in cat_name or "مواصلات" in cat_name:
                    pill_cls = "cat-pill gold"
                else:
                    pill_cls = "cat-pill"

                is_open = place.get("is_open", True)
                status_badge = (
                    '<span class="status-open">● مفتوح الآن</span>'
                    if is_open
                    else '<span class="status-closed">● مغلق</span>'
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
                                <div class="place-sub">📍 بنها — {place.get('area', '')}</div>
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

                if st.button(f"عرض التفاصيل الكاملة — {place['name']}", key=f"details_btn_{place['id']}"):
                    show_place_details(place)

with tab_info:
    col_t, col_e = st.columns(2)

    with col_t:
        st.subheader("🚐 خطوط السرفيس والمواقف في بنها")
        routes = [
            {
                "from": "الموقف العمومي الجديد (الزراعة)",
                "to": "القاهرة والدلتا",
                "stops": "خطوط: القاهرة (عبود/المؤسسة) - طنطا - الزقازيق - المنصورة - شبين الكوم",
                "fare": "موقف رئيسي",
            },
            {
                "from": "المحطة",
                "to": "الفلل والجامعة",
                "stops": "شارع فريد ندا ← مجمع الكليات ← مستشفى الجامعة",
                "fare": "سرفيس داخلي",
            },
            {
                "from": "الموقف الرئيسي",
                "to": "وسط البلد",
                "stops": "شارع المحطة ← ميدان الساعة ← البنك الأهلي",
                "fare": "5 جنيه",
            },
            {
                "from": "حي الزهور",
                "to": "المنطقة الصناعية",
                "stops": "المدرسة الثانوية ← المستشفى العام ← الكوبري",
                "fare": "6 جنيه",
            },
        ]
        for r in routes:
            st.markdown(
                f"""
                <div class="info-box">
                    <h4 style="margin: 0 0 6px 0; color: #0F172A; font-weight: 800;">🟢 {r['from']} ⬅️ 🔴 {r['to']}</h4>
                    <p style="margin: 0; font-size: 0.9rem; color: #475569;"><b>المسار:</b> {r['stops']}</p>
                    <span class="fare-badge">💵 {r['fare']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col_e:
        st.subheader("🚨 أرقام الطوارئ والخدمات العاجلة")
        emergencies = [
            ("🚑 الإسعاف الرئيسي", "123"),
            ("🚓 شرطة النجدة", "122"),
            ("🚒 المطافئ والحماية المدنية", "180"),
            ("⚡ طوارئ كهرباء القليوبية", "121"),
            ("💧 طوارئ مياه الشرب", "125"),
            ("🔥 طوارئ الغاز الطبيعي", "129"),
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
                st.link_button(f"اتصال ({num})", f"tel:{num}", use_container_width=True, key=f"emg_{num}")

with tab_add:
    st.subheader("➕ أضف مكانًا جديدًا لدليل بنها")
    with st.form("add_place_form", clear_on_submit=True):
        new_name = st.text_input("اسم المكان أو الخدمة *", placeholder="مثال: مطعم البركة / صيدلية الشفاء")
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
            new_area = st.text_input("المنطقة في بنها *", placeholder="مثال: الفلل، فريد ندا، وسط البلد")

        col_c, col_d = st.columns(2)
        with col_c:
            new_phone = st.text_input("رقم الهاتف أو الدليفري *", placeholder="مثال: 010xxxxxxxx")
        with col_d:
            new_hours = st.text_input("مواعيد العمل", placeholder="مثال: 9:00 ص - 12:00 ص")

        new_desc = st.text_area("وصف مختصر والعنوان التفصيلي", placeholder="مثال: بجوار بوابة الكلية - متاح دليفري")
        new_is_open = st.checkbox("مفتوح الآن", value=True)
        submitted = st.form_submit_button("حفظ ونشر في الدليل")

        if submitted:
            clean_name = new_name.strip()
            clean_area = new_area.strip()
            clean_phone = new_phone.strip()

            if not clean_name or not clean_area or not clean_phone:
                st.error("⚠️ يرجى ملء الحقول الأساسية (الاسم، المنطقة، رقم الهاتف).")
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
                st.success("✅ تمت إضافة المكان للدليل بنجاح! افتح تبويب (الدليل الشامل) لمشاهدته.")
