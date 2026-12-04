import streamlit as st
import time

# 1. إعدادات الصفحة (Mobile-First & RTL)
st.set_page_config(page_title="دليل الخدمات والمواصلات", page_icon="📍", layout="centered")

# 10. نظام التصميم (Design System + RTL + خطوط عربية)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Cairo', sans-serif !important;
        direction: rtl;
        text-align: right;
    }
    .stButton > button {
        width: 100%;
        min-height: 48px;
        border-radius: 10px;
        font-weight: 600;
    }
    .place-card {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }
    .badge-open {
        background-color: #e6f4ea;
        color: #1e8e3e;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: bold;
    }
    .badge-closed {
        background-color: #fce8e6;
        color: #d93025;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: bold;
    }
    .emergency-btn {
        display: block;
        background-color: #d93025;
        color: white !important;
        text-align: center;
        padding: 12px;
        border-radius: 10px;
        text-decoration: none;
        font-weight: bold;
        margin-bottom: 8px;
    }
    .action-link {
        display: inline-block;
        padding: 8px 14px;
        border-radius: 8px;
        text-decoration: none;
        font-weight: 600;
        font-size: 0.9em;
        margin-left: 6px;
    }
    .call-btn { background-color: #0f4c81; color: white !important; }
    .wa-btn { background-color: #25D366; color: white !important; }
    </style>
""", unsafe_allow_html=True)

# بيانات مبدئية في الذاكرة (Session State)
if "places" not in st.session_state:
                    st.session_state.places = [
            {
                "id": 1,
                "name": "مستشفى بنها الجامعي",
                "category": "مستشفيات وعيادات",
                "area": "حي الفلل",
                "is_open": True,
                "phone": "",
                "address": "حي الفلل، بنها، القليوبية",
                "hours": "24 ساعة",
                "map_url": "https://maps.google.com/?q=Benha+University+Hospital"
            },
            {
                "id": 2,
                "name": "مستشفى بنها العام",
                "category": "مستشفيات وعيادات",
                "area": "وسط البلد",
                "is_open": True,
                "phone": "",
                "address": "وسط مدينة بنها، القليوبية",
                "hours": "24 ساعة",
                "map_url": "https://maps.google.com/?q=Benha+General+Hospital"
            },
            {
                "id": 3,
                "name": "صيدلية خدمة 24 ساعة - المحطة",
                "category": "صيدليات",
                "area": "وسط البلد",
                "is_open": True,
                "phone": "",
                "address": "ميدان المحطة / وسط البلد، بنها",
                "hours": "24 ساعة",
                "map_url": "https://maps.google.com/?q=Benha+Station"
            },
            {
                "id": 4,
                "name": "صيدلية بنها الجديدة",
                "category": "صيدليات",
                "area": "بنها الجديدة",
                "is_open": True,
                "phone": "",
                "address": "بنها الجديدة، بنها",
                "hours": "09:00 صباحاً - 12:00 منتصف الليل",
                "map_url": "https://maps.google.com/?q=New+Benha"
            },
            {
                "id": 5,
                "name": "مطعم كشري ومكرونات - سعد زغلول",
                "category": "مطاعم",
                "area": "وسط البلد",
                "is_open": True,
                "phone": "",
                "address": "شارع سعد زغلول، وسط البلد، بنها",
                "hours": "11:00 صباحاً - 12:30 منتصف الليل",
                "map_url": "https://maps.google.com/?q=Saad+Zaghloul+Benha"
            },
            {
                "id": 6,
                "name": "مطعم بيتزا وفطائر شرقي - فريد ندا",
                "category": "مطاعم",
                "area": "شارع فريد ندا",
                "is_open": True,
                "phone": "",
                "address": "شارع فريد ندا، بنها",
                "hours": "12:00 ظهراً - 01:00 صباحاً",
                "map_url": "https://maps.google.com/?q=Farid+Nada+Street+Benha"
            },
            {
                "id": 7,
                "name": "مطعم سوري (شاورما وبروست)",
                "category": "مطاعم",
                "area": "وسط البلد",
                "is_open": True,
                "phone": "",
                "address": "قرب محطة قطار بنها، وسط البلد",
                "hours": "12:00 ظهراً - 02:00 صباحاً",
                "map_url": "https://maps.google.com/?q=Benha+Train+Station"
            },
            {
                "id": 8,
                "name": "مطعم أسماك ومأكولات بحرية - الكورنيش",
                "category": "مطاعم",
                "area": "كورنيش النيل",
                "is_open": True,
                "phone": "",
                "address": "كورنيش النيل، بنها",
                "hours": "12:00 ظهراً - 12:00 منتصف الليل",
                "map_url": "https://maps.google.com/?q=Nile+Corniche+Benha"
            },
            {
                "id": 9,
                "name": "مطعم كبدة ومخ وسجق - أتريب",
                "category": "مطاعم",
                "area": "أتريب",
                "is_open": True,
                "phone": "",
                "address": "منطقة أتريب، بنها",
                "hours": "01:00 ظهراً - 01:00 صباحاً",
                "map_url": "https://maps.google.com/?q=Atrib+Benha"
            },
            {
                "id": 10,
                "name": "كافيه ومشروبات - الكورنيش",
                "category": "كافيهات",
                "area": "كورنيش النيل",
                "is_open": True,
                "phone": "",
                "address": "كورنيش النيل، بنها",
                "hours": "08:00 صباحاً - 01:00 صباحاً",
                "map_url": "https://maps.google.com/?q=Nile+Corniche+Benha"
            },
            {
                "id": 11,
                "name": "محل حلويات شرقية وغربية - فريد ندا",
                "category": "حلويات",
                "area": "شارع فريد ندا",
                "is_open": True,
                "phone": "",
                "address": "شارع فريد ندا، بنها",
                "hours": "10:00 صباحاً - 12:00 منتصف الليل",
                "map_url": "https://maps.google.com/?q=Farid+Nada+Street+Benha"
            },
            {
                "id": 12,
                "name": "مكتبة وتصوير مستندات - جامعة بنها",
                "category": "خدمات وطلاب",
                "area": "حي الفلل",
                "is_open": True,
                "phone": "",
                "address": "محيط جامعة بنها / حي الفلل",
                "hours": "08:30 صباحاً - 10:00 مساءً",
                "map_url": "https://maps.google.com/?q=Benha+University"
            },
            {
                "id": 13,
                "name": "موقف بنها الرئيسي",
                "category": "مواصلات",
                "area": "وسط البلد",
                "is_open": True,
                "phone": "",
                "address": "الموقف الرئيسي، بنها",
                "hours": "24 ساعة",
                "map_url": "https://maps.google.com/?q=Benha+Bus+Station"
            },
            {
                "id": 14,
                "name": "محطة قطار بنها",
                "category": "مواصلات",
                "area": "وسط البلد",
                "is_open": True,
                "phone": "",
                "address": "ميدان المحطة، وسط بنها",
                "hours": "24 ساعة",
                "map_url": "https://maps.google.com/?q=Benha+Railway+Station"
            },
                    ]
    
        
    

# 5. نافذة تفاصيل المكان (Modal Dialog)
@st.dialog("تفاصيل المكان")
def show_place_details(place):
    st.subheader(place["name"])
    st.caption(f"التصنيف: {place['category']} | المنطقة: {place['area']}")
    st.divider()
    st.write(f"📍 **العنوان التفصيلي:** {place['address']}")
    st.write(f"🕒 **مواعيد العمل:** {place['hours']}")
    st.write(f"📞 **رقم الهاتف:** `{place['phone']}`")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.link_button("📞 اتصال", f"tel:{place['phone']}", use_container_width=True)
    with col2:
        st.link_button("💬 واتساب", f"https://wa.me/{place['whatsapp']}", use_container_width=True)
    with col3:
        st.link_button("🗺️ الخريطة", place["map_url"], use_container_width=True)

# 2. أولوية الوصول السريع: شريط الطوارئ العلوي
st.title("📍 دليل المدينة السريع")
with st.expander("🚨 أرقام الطوارئ السريعة (اضغط للاتصال الفوري)", expanded=False):
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<a href="tel:123" class="emergency-btn">🚑 الإسعاف (123)</a>', unsafe_allow_html=True)
    with c2:
        st.markdown('<a href="tel:122" class="emergency-btn">🚓 النجدة (122)</a>', unsafe_allow_html=True)
    with c3:
        st.markdown('<a href="tel:180" class="emergency-btn">🚒 المطافئ (180)</a>', unsafe_allow_html=True)

# شريط التنقل الرئيسي
tab_explore, tab_transport, tab_add = st.tabs(["🔍 استكشاف الأماكن", "🚐 خطوط المواصلات", "➕ إضافة مكان"])

# --- التبويب الأول: البحث، الفلترة، والكروت ---
with tab_explore:
    # 3. نظام البحث والفلترة
    search_query = st.text_input("ابحث بالاسم أو الخدمة...", placeholder="مثال: صيدلية، مطعم، سباك...")
    
    f_col1, f_col2, f_col3 = st.columns([2, 2, 1.5])
    with f_col1:
        areas = ["الكل"] + list(set(p["area"] for p in st.session_state.places))
        selected_area = st.selectbox("المنطقة", areas)
    with f_col2:
        categories = ["الكل"] + list(set(p["category"] for p in st.session_state.places))
        selected_cat = st.selectbox("التصنيف", categories)
    with f_col3:
        st.write("")
        only_open = st.toggle("مفتوح الآن")

    # تطبيق الفلترة
    filtered_places = []
    for p in st.session_state.places:
        if search_query and search_query not in p["name"] and search_query not in p["category"]:
            continue
        if selected_area != "الكل" and p["area"] != selected_area:
            continue
        if selected_cat != "الكل" and p["category"] != selected_cat:
            continue
        if only_open and not p["is_open"]:
            continue
        filtered_places.append(p)

    st.divider()

    # 9. حالات الواجهة: لا توجد نتائج
    if not filtered_places:
        st.info("😕 لا توجد نتائج مطابقة لبحثك. جرب تغيير الفلاتر أو البحث بكلمة أخرى.")
    else:
        # 4. تصميم الكروت (Cards)
        for place in filtered_places:
            status_html = '<span class="badge-open">● مفتوح الآن</span>' if place["is_open"] else '<span class="badge-closed">● مغلق</span>'
            
            st.markdown(f"""
            <div class="place-card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <h4 style="margin:0;">{place['name']}</h4>
                    {status_html}
                </div>
                <p style="color: #666; font-size: 0.9em; margin: 6px 0;">
                    🏷️ {place['category']} &nbsp;|&nbsp; 📍 {place['area']} &nbsp;|&nbsp; 📞 {place['phone']}
                </p>
                <div style="margin-top: 10px;">
                    <a href="tel:{place['phone']}" class="action-link call-btn">📞 اتصال</a>
                    <a href="https://wa.me/{place.get('whatsapp') or place.get('phone', '')}" target="_blank" class="action-link wa-btn">💬 واتساب</a>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"عرض التفاصيل والموقع لـ ({place['name']})", key=f"btn_{place['id']}"):
                show_place_details(place)

# --- التبويب الثاني: قسم المواصلات (المتطلب 6) ---
with tab_transport:
    st.subheader("🚐 خطوط السرفيس والمواقف")
    routes = [
        {"from": "الموقف الرئيسي", "to": "وسط البلد", "stops": "شارع المحطة ← ميدان الساعة ← البنك الأهلي", "fare": "5 جنيه"},
        {"from": "حي الزهور", "to": "المنطقة الصناعية", "stops": "المدرسة الثانوية ← المستشفى العام ← الكوبري", "fare": "6 جنيه"},
    ]
    for r in routes:
        st.markdown(f"""
        <div class="place-card">
            <h4 style="margin:0; color:#0f4c81;">🟢 {r['from']} &nbsp;⬅️&nbsp; 🔴 {r['to']}</h4>
            <p style="margin: 8px 0; font-size: 0.95em;"><b>نقاط المرور:</b> {r['stops']}</p>
            <span style="background:#f1f3f4; padding:4px 10px; border-radius:6px; font-size:0.85em;">💵 الأجرة التقديرية: {r['fare']}</span>
        </div>
        """, unsafe_allow_html=True)

# --- التبويب الثالث: نموذج إضافة مكان (المتطلب 8 و 9) ---
with tab_add:
    st.subheader("➕ أضف مكاناً جديداً للدليل")
    with st.form("add_place_form", clear_on_submit=True):
        new_name = st.text_input("اسم المكان *")
        col_a, col_b = st.columns(2)
        with col_a:
            new_cat = st.selectbox("التصنيف *", ["صيدليات", "مطاعم", "خدمات وصيانة", "عيادات", "سوبر ماركت"])
        with col_b:
            new_area = st.text_input("المنطقة / الحي *")
            
        col_c, col_d = st.columns(2)
        with col_c:
            new_phone = st.text_input("رقم الهاتف *")
        with col_d:
            new_hours = st.text_input("مواعيد العمل", placeholder="مثال: 9 ص - 11 م")
            
        new_address = st.text_input("العنوان التفصيلي")
        submitted = st.form_submit_button("حفظ ونشر المكان")
        
        if submitted:
            if not new_name or not new_area or not new_phone:
                st.error("⚠️ يرجى ملء الحقول الأساسية (الاسم، المنطقة، الهاتف).")
            else:
                with st.spinner("جاري إضافة المكان..."):
                    time.sleep(0.8)
                    st.session_state.places.append({
                        "id": len(st.session_state.places) + 1,
                        "name": new_name,
                        "category": new_cat,
                        "area": new_area,
                        "is_open": True,
                        "phone": new_phone,
                        "whatsapp": f"2{new_phone}" if new_phone.startswith("0") else new_phone,
                        "address": new_address or "غير محدد",
                        "hours": new_hours or "غير محدد",
                        "map_url": "https://maps.google.com"
                    })
                st.success("✅ تمت الإضافة بنجاح! يمكنك رؤيته الآن في تبويب الاستكشاف.")
