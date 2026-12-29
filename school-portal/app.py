import streamlit as st
from datetime import datetime

# ==============================================================================
# ۱. تنظیمات صفحه و استایل الهام‌گرفته از تم «رادین» (سبز جنگلی، نعنایی و سفید)
# فونت کامل لاله‌زار (Lalezar) + راست‌چین کامل + تکست‌باکس سفید با متن مشکی پرکنتراست
# ==============================================================================
st.set_page_config(
    page_title="سامانه پایه هفتم مکتب الامیر",
    page_icon="🎓",
    layout="wide"
)

st.warning("⚠️ این نسخه نمایشی است. لطفاً اطلاعات واقعی مانند کد ملی، شماره تلفن یا رمز عبور خود را وارد نکنید.")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lalezar&display=swap');

/* اجباری کردن راست‌چین (RTL) و فونت لاله‌زار روی کل عناصر */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"],
[data-testid="stMarkdownContainer"],
[data-testid="stAlert"],
[data-testid="stExpander"] {
    direction: rtl !important;
    text-align: right !important;
    font-family: 'Lalezar', sans-serif !important;
}

/* پس‌زمینه بیرونی سبز جنگلی دقیقاً مشابه بنر رادین */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
header[data-testid="stHeader"] {
    background: linear-gradient(135deg, #1b4733 0%, #276347 50%, #163b2a 100%) !important;
    color: #111827 !important;
}

/* حفظ فونت آیکون‌های داخلی استریم‌لیت (چشم رمز و فلش منوها) */
[data-testid="stIconMaterial"] {
    font-family: 'Material Symbols Rounded' !important;
    direction: ltr !important;
    color: #1b4733 !important;
}

/* بدنه اصلی سایت: سفید تمیز و حرفه‌ای روی پس‌زمینه سبز */
div.block-container {
    background-color: #ffffff !important;
    border: 3px solid #a7f3d0 !important;
    border-radius: 26px !important;
    padding: 2rem 2.2rem !important;
    margin-top: 1.5rem !important;
    margin-bottom: 2.5rem !important;
    max-width: 1120px !important;
    box-shadow: 0 18px 50px rgba(0, 0, 0, 0.28) !important;
    direction: rtl !important;
    text-align: right !important;
    color: #111827 !important;
}

h1, h2, h3, h4 {
    font-family: 'Lalezar', sans-serif !important;
    color: #163b2a !important;
    letter-spacing: 0.3px;
    direction: rtl !important;
    text-align: right !important;
}

p, span, label, li, th, td {
    font-family: 'Lalezar', sans-serif !important;
    direction: rtl !important;
    text-align: right !important;
}

/* هدر اصلی مدرسه با استایل دقیق بنر رادین (سبز جنگلی + تیتر سبز نعنایی روشن) */
.school-header {
    background: linear-gradient(125deg, #1f543c 0%, #2c6e50 60%, #194531 100%);
    border: 2px solid #86efac;
    border-right: 9px solid #bbf7d0;
    border-radius: 20px;
    padding: 24px 28px;
    margin-bottom: 18px;
    box-shadow: 0 10px 26px rgba(22, 59, 42, 0.28);
}
.school-title {
    color: #d1fae5 !important;
    font-size: 34px !important;
    line-height: 1.3;
    margin: 0;
}
.school-sub {
    color: #ffffff !important;
    font-size: 17px !important;
    margin-top: 6px;
}

/* نوار راهنمای بالای فرم‌ها */
.input-guide {
    background-color: #ecfdf5;
    border: 2px dashed #1f543c;
    border-radius: 14px;
    padding: 12px 16px;
    margin-bottom: 18px;
    color: #064e3b !important;
    font-size: 17px;
}

/* ========================================================================= */
/* تکست‌باکس‌ها با کنتراست حداکثری: پس‌زمینه سفید خالص + حاشیه سبز تیره + متن مشکی */
/* ========================================================================= */
[data-testid="stWidgetLabel"] {
    direction: rtl !important;
    text-align: right !important;
    width: 100% !important;
}
[data-testid="stWidgetLabel"] p {
    color: #064e3b !important;
    font-size: 18px !important;
    margin-bottom: 4px !important;
}

div[data-baseweb="input"],
div[data-baseweb="base-input"],
div[data-baseweb="select"] > div,
div[data-baseweb="textarea"] {
    background-color: #ffffff !important;
    border: 2.5px solid #1b4733 !important;
    border-radius: 12px !important;
    color: #000000 !important;
    direction: rtl !important;
    text-align: right !important;
    box-shadow: 0 2px 8px rgba(27, 71, 51, 0.12) !important;
    transition: all 0.2s ease-in-out;
}
div[data-baseweb="input"] > div {
    background-color: transparent !important;
    border: none !important;
}
div[data-baseweb="input"]:focus-within,
div[data-baseweb="select"] > div:focus-within {
    border-color: #059669 !important;
    box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.25) !important;
}

/* نوشته‌های داخل تکست‌باکس: کاملاً مشکی با فونت لاله‌زار */
input, textarea,
div[data-baseweb="select"] span,
div[data-baseweb="select"] input {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: transparent !important;
    font-family: 'Lalezar', sans-serif !important;
    direction: rtl !important;
    text-align: right !important;
    caret-color: #000000 !important;
    font-size: 18px !important;
}
input::placeholder, textarea::placeholder {
    color: #4b5563 !important;
    -webkit-text-fill-color: #4b5563 !important;
    opacity: 1 !important;
    font-size: 16px !important;
}

/* تگ‌های انتخاب‌شده در Multiselect (سبز تیره با متن سفید، بدون قرمز!) */
span[data-baseweb="tag"] {
    background-color: #1f543c !important;
    color: #ffffff !important;
    border-radius: 8px !important;
}
span[data-baseweb="tag"] span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* منوی بازشونده لیست‌های کشویی */
div[data-baseweb="popover"], ul[role="listbox"] {
    background-color: #ffffff !important;
    color: #000000 !important;
    direction: rtl !important;
    text-align: right !important;
    border: 2px solid #1b4733 !important;
}
li[role="option"] {
    direction: rtl !important;
    text-align: right !important;
    color: #000000 !important;
    font-family: 'Lalezar', sans-serif !important;
    font-size: 17px !important;
}
li[role="option"]:hover, li[aria-selected="true"] {
    background-color: #d1fae5 !important;
    color: #064e3b !important;
}

/* دکمه‌ها (سبز جنگلی و سبز نعنایی) */
div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #1b4733, #2c6e50) !important;
    color: #ffffff !important;
    border: 2px solid #143827 !important;
    border-radius: 12px !important;
    font-family: 'Lalezar', sans-serif !important;
    font-size: 19px !important;
    padding: 10px 18px !important;
    box-shadow: 0 5px 14px rgba(27, 71, 51, 0.25);
}
div.stButton > button[kind="primary"] p {
    color: #ffffff !important;
}
div.stButton > button[kind="primary"]:hover {
    background: linear-gradient(90deg, #143827, #1f543c) !important;
    border-color: #6ee7b7 !important;
}
div.stButton > button[kind="secondary"] {
    background-color: #f0fdf4 !important;
    color: #14532d !important;
    border: 2px solid #2c6e50 !important;
    border-radius: 12px !important;
    font-family: 'Lalezar', sans-serif !important;
    font-size: 18px !important;
    padding: 10px 18px !important;
}
div.stButton > button[kind="secondary"] p {
    color: #14532d !important;
}

/* نوار پیشرفت سبز */
div[data-testid="stProgress"] > div > div > div > div {
    background-color: #276347 !important;
}

/* حذف کامل رنگ قرمز از پیام‌های هشدار و خطای پیش‌فرض استریم‌لیت */
[data-testid="stAlert"] {
    background-color: #f0fdf4 !important;
    border: 2px solid #1f543c !important;
    border-right: 6px solid #1b4733 !important;
    border-radius: 12px !important;
    color: #064e3b !important;
}
[data-testid="stAlert"] p {
    color: #064e3b !important;
    font-size: 17px !important;
}

/* باکس خطا/هشدار اختصاصی بدون رنگ قرمز (کهربایی و ذغالی خوانا) */
.custom-warn {
    background-color: #fefce8;
    border: 2px solid #ca8a04;
    border-right: 7px solid #854d0e;
    border-radius: 14px;
    padding: 14px 18px;
    margin: 12px 0;
    color: #1f2937 !important;
    font-size: 17px;
    line-height: 1.8;
}

/* تب‌های پنل */
[data-baseweb="tab-list"] {
    direction: rtl !important;
    justify-content: flex-start !important;
    gap: 8px;
    border-bottom: 2px solid #d1fae5;
}
button[data-baseweb="tab"] {
    background-color: #f0fdf4 !important;
    color: #1b4733 !important;
    border: 1.5px solid #a7f3d0 !important;
    border-radius: 12px 12px 0 0 !important;
    padding: 8px 18px !important;
    font-size: 17px !important;
}
button[data-baseweb="tab"] p {
    color: #1b4733 !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    background-color: #1f543c !important;
    color: #ffffff !important;
    border-color: #1f543c !important;
}
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #ffffff !important;
}
div[data-baseweb="tab-highlight"] {
    background-color: #059669 !important;
}

/* کارت‌های آمار (Metric) */
[data-testid="stMetric"] {
    background-color: #f5fbf7 !important;
    border: 2px solid #2c6e50 !important;
    border-top: 5px solid #1b4733 !important;
    border-radius: 16px !important;
    padding: 14px !important;
    direction: rtl !important;
    text-align: right !important;
}
[data-testid="stMetricLabel"] p {
    color: #1f543c !important;
    font-size: 16px !important;
}
[data-testid="stMetricValue"] div {
    color: #000000 !important;
    font-size: 26px !important;
}

/* کشوی بازشونده (Expander) */
[data-testid="stExpander"] {
    background-color: #f5fbf7 !important;
    border: 1.5px solid #2c6e50 !important;
    border-radius: 14px !important;
}
[data-testid="stExpander"] summary p {
    color: #163b2a !important;
    font-size: 17px !important;
}

/* کارت دانش‌آموزی اختصاصی با استایل سبز و سفید رادین */
.id-card {
    background: linear-gradient(155deg, #f5fbf7 0%, #ffffff 55%, #ecfdf5 100%);
    border: 2.5px solid #1f543c;
    border-top: 8px solid #1b4733;
    border-radius: 22px;
    padding: 24px;
    box-shadow: 0 10px 26px rgba(27, 71, 51, 0.14);
    margin-bottom: 18px;
}
.id-card-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    border-bottom: 2px solid #bbf7d0;
    padding-bottom: 14px;
    margin-bottom: 16px;
}
.badge-green {
    background: #1f543c;
    color: #d1fae5 !important;
    border: 1.5px solid #143827;
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 15px;
}
.badge-mint {
    background: #d1fae5;
    color: #064e3b !important;
    border: 1.5px solid #2c6e50;
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 15px;
}
.info-box {
    background: #ffffff;
    border: 1.5px solid #a7f3d0;
    border-right: 5px solid #276347;
    border-radius: 12px;
    padding: 13px 16px;
    margin-bottom: 10px;
    color: #111827 !important;
    font-size: 17px;
}
.msg-card {
    background: #f5fbf7;
    border: 1.5px solid #86efac;
    border-right: 6px solid #1f543c;
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 10px;
    color: #111827 !important;
    font-size: 17px;
}
.log-card {
    background: #f8faf9;
    border: 1.5px solid #cbd5e1;
    border-right: 6px solid #1b4733;
    border-radius: 10px;
    padding: 10px 14px;
    margin-bottom: 8px;
    color: #111827 !important;
    font-size: 16px;
}

/* جدول ۱۰۰٪ راست‌چین */
.rtl-table-wrap {
    overflow-x: auto;
    border-radius: 14px;
    border: 2px solid #1f543c;
    background: #ffffff;
    margin-bottom: 14px;
}
.rtl-table {
    width: 100%;
    border-collapse: collapse;
    direction: rtl !important;
    text-align: right !important;
    font-size: 16px;
}
.rtl-table th {
    background: #1f543c;
    color: #d1fae5 !important;
    padding: 12px 14px;
    border-bottom: 2px solid #143827;
}
.rtl-table td {
    padding: 11px 14px;
    color: #111827 !important;
    border-bottom: 1px solid #d1fae5;
}
.rtl-table tr:nth-child(even) td {
    background: #f5fbf7;
}
.rtl-table tr:hover td {
    background: #d1fae5;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# ۲. جدول تبدیل اعداد فارسی و انگلیسی با متدهای رشته (maketrans و translate)
# ==============================================================================
to_fa = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹/")
to_en = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩/٫", "01234567890123456789..")

# زمان فعلی با اعداد فارسی برای ثبت در تاریخچه فعالیت‌ها
now_fa = datetime.now().strftime("%H:%M:%S").translate(to_fa)

# ==============================================================================
# ۳. ساخت لیست‌های موازی برای ذخیره اطلاعات دانش‌آموزان و تاریخچه فعالیت‌ها
# ==============================================================================
class_options = [
    "هفتم الف - شهید متین نجار",
    "هفتم ب - شهید مجید تجن جاری"
]
avatar_options = ["🦁", "🦅", "🚀", "💻", "⚽", "🎓", "🎨", "♟️", "🌟"]
subject_options = ["ریاضی", "کامپیوتر و برنامه‌نویسی", "علوم تجربی", "ادبیات فارسی", "زبان انگلیسی", "عربی", "مطالعات اجتماعی", "ورزش"]
sport_options = ["فوتبال", "فوتسال", "والیبال", "بسکتبال", "شنا", "تکواندو", "شطرنج", "تنیس روی میز", "دوومیدانی"]
art_options = ["گرافیک و تدوین", "نقاشی و طراحی", "خوشنویسی", "عکاسی", "تئاتر", "رباتیک", "سرود و موسیقی", "علاقه خاص دیگری ندارم"]
skill_options = ["برنامه‌نویسی پایتون", "فوتبال", "شطرنج", "طراحی و نقاشی", "روبیک", "تدوین ویدیو", "کتاب‌خوانی", "رباتیک", "سخنرانی و اجرا", "زبان انگلیسی"]

if "names" not in st.session_state:
    # ۲ دانش‌آموز نمونه از پیش ثبت‌شده
    st.session_state.names = ["امیرعلی رضایی", "حسین کریمی"]
    st.session_state.fathers = ["محمد", "علی"]
    st.session_state.national_ids = ["0011223344", "0055667788"]
    st.session_state.ages = [13, 14]
    st.session_state.usernames = ["amir1405", "hossein7"]
    st.session_state.grades = [19.5, 17.25]
    st.session_state.passwords = ["123456", "778899"]

    # اطلاعات تکمیلی مرحله دوم
    st.session_state.classes = [
        "هفتم الف - شهید متین نجار",
        "هفتم ب - شهید مجید تجن جاری"
    ]
    st.session_state.avatars = ["🚀", "⚽"]
    st.session_state.fav_subjects = ["کامپیوتر و برنامه‌نویسی", "ریاضی"]
    st.session_state.sports = ["فوتسال", "فوتبال"]
    st.session_state.arts = ["گرافیک و تدوین", "خوشنویسی"]
    st.session_state.skills_list = [
        ["برنامه‌نویسی پایتون", "شطرنج", "روبیک"],
        ["فوتبال", "کتاب‌خوانی"]
    ]
    st.session_state.parent_phones = ["09121112233", "09124445566"]
    st.session_state.goals = ["مهندس هوش مصنوعی", "پزشک جراح"]
    st.session_state.mottos = [
        "تلاش امروز، موفقیت فرداست!",
        "با نظم و پشتکار به هر هدفی می‌رسیم."
    ]

    # ردیف‌های جدول عمومی هم‌کلاسی‌ها (بدون نمایش اطلاعات محرمانه)
    st.session_state.classmate_rows = [
        "<tr><td>🚀 امیرعلی رضایی</td><td>هفتم الف - شهید متین نجار</td><td>کامپیوتر و برنامه‌نویسی</td><td>فوتسال</td><td>گرافیک و تدوین</td></tr>",
        "<tr><td>⚽ حسین کریمی</td><td>هفتم ب - شهید مجید تجن جاری</td><td>ریاضی</td><td>فوتبال</td><td>خوشنویسی</td></tr>"
    ]

    # ردیف‌های جدول کامل مدیریت (با نمایش رمز، کد ملی، تلفن و معدل)
    st.session_state.admin_rows = [
        "<tr><td>🚀 امیرعلی رضایی</td><td>محمد</td><td>۰۰۱۱۲۲۳۳۴۴</td><td>۱۳</td><td>amir1405</td><td>123456</td><td>۱۹/۵</td><td>هفتم الف - شهید متین نجار</td><td>۰۹۱۲۱۱۱۲۲۳۳</td></tr>",
        "<tr><td>⚽ حسین کریمی</td><td>علی</td><td>۰۰۵۵۶۶۷۷۸۸</td><td>۱۴</td><td>hossein7</td><td>778899</td><td>۱۷/۲۵</td><td>هفتم ب - شهید مجید تجن جاری</td><td>۰۹۱۲۴۴۴۵۵۶۶</td></tr>"
    ]

    # لیست پیام‌های تابلوی دانش‌آموزی
    st.session_state.messages = [
        "<div class='msg-card'><b style='color:#1b4733;'>🚀 امیرعلی رضایی (هفتم الف - شهید متین نجار):</b><br>سلام بچه‌ها! مسابقه برنامه‌نویسی هفته آینده خیلی جذابه، حتماً شرکت کنید.</div>",
        "<div class='msg-card'><b style='color:#1b4733;'>⚽ حسین کریمی (هفتم ب - شهید مجید تجن جاری):</b><br>سلام به همه هفتمی‌های مکتب الامیر! تیم فوتسال کلاسمون آماده مسابقه‌ست ✨</div>"
    ]

    # لیست تاریخچه تمام اتفاقات و کارهای کاربران (برای پنل مدیریت ss)
    st.session_state.activity_logs = [
        f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🌱 راه‌اندازی سامانه مکتب الامیر با ۲ دانش‌آموز نمونه (امیرعلی رضایی و حسین کریمی).</div>"
    ]

    # متغیرهای وضعیت صفحه
    st.session_state.active_tab = "register"
    st.session_state.reg_step = 1
    st.session_state.logged_in = False
    st.session_state.current_index = -1
    st.session_state.failed_attempts = 0
    st.session_state.just_registered = ""
    st.session_state.admin_mode = False
    st.session_state.code_box_key = 0

    # حافظه موقت بین مرحله ۱ و ۲ ثبت‌نام
    st.session_state.temp_name = ""
    st.session_state.temp_father = ""
    st.session_state.temp_nid = ""
    st.session_state.temp_age_txt = ""
    st.session_state.temp_grade_txt = ""
    st.session_state.temp_age = 13
    st.session_state.temp_grade = 18.5
    st.session_state.temp_username = ""
    st.session_state.temp_password = ""

# ==============================================================================
# ۴. هدر رسمی مدرسه مکتب الامیر + کادر دسترسی سریع مدیریت (کد ss)
# ==============================================================================
st.markdown(
    "<div class='school-header'>"
    "<div class='school-title'>🎓 سامانه هوشمند دانش‌آموزی مدرسه مکتب الامیر</div>"
    "<div class='school-sub'>دبیرستان دوره اول — ویژه دانش‌آموزان <b>پایه هفتم</b> (کلاس شهید متین نجار و کلاس شهید مجید تجن جاری)</div>"
    "</div>",
    unsafe_allow_html=True
)

# کادر دسترسی سریع در بالای صفحه (با زدن ss وارد پنل مدیریت کل می‌شود)
if not st.session_state.admin_mode:
    ac1, ac2 = st.columns([4, 1])
    with ac1:
        secret_in = st.text_input(
            "🔑 کادر دسترسی سریع سامانه:",
            placeholder="👈 کد دسترسی ویژه را اینجا وارد کنید و Enter بزنید...",
            key=f"secret_box_{st.session_state.code_box_key}"
        )
    with ac2:
        st.markdown("<div style='height:32px;'></div>", unsafe_allow_html=True)
        secret_btn = st.button("بررسی کد 🔓", type="secondary", use_container_width=True)

    # شرط ورود به پنل مدیریت با عبارت ss (با متدهای رشته strip و lower)
    if secret_in.strip().lower() == "ss" or (secret_btn and secret_in.strip().lower() == "ss"):
        st.session_state.admin_mode = True
        st.session_state.code_box_key = st.session_state.code_box_key + 1
        st.session_state.activity_logs.insert(
            0,
            f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 👑 ورود به پنل مدیریت کل از طریق کد <b>ss</b> انجام شد.</div>"
        )
        st.rerun()
    elif secret_btn and secret_in.strip() != "":
        st.session_state.activity_logs.insert(
            0,
            f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🔎 تلاش نامعتبر در کادر دسترسی سریع با مقدار: «{secret_in.strip().replace('<', '').replace('>', '')}»</div>"
        )
        st.markdown("<div class='custom-warn'>⚠️ کد واردشده معتبر نیست.</div>", unsafe_allow_html=True)

# ==============================================================================
# ۵. بخش ویژه: پنل مدیریت کل (وقتی در تکست‌باکس ss وارد شود)
# ==============================================================================
if st.session_state.admin_mode:
    ad_top1, ad_top2 = st.columns([4, 1])
    with ad_top1:
        st.markdown("## 👑 پنل مدیریت کل سامانه مکتب الامیر (دسترسی کامل ss)")
        st.markdown("شما به تمام دانش‌آموزان، رمزها، فعالیت‌ها و ابزارهای ویرایش و حذف دسترسی کامل دارید.")
    with ad_top2:
        if st.button("🔙 بازگشت به سایت", type="primary", use_container_width=True):
            st.session_state.admin_mode = False
            st.rerun()

    # آمار کلی در بالای پنل مدیریت
    total_u_fa = str(len(st.session_state.names)).translate(to_fa)
    total_logs_fa = str(len(st.session_state.activity_logs)).translate(to_fa)
    total_msgs_fa = str(len(st.session_state.messages)).translate(to_fa)
    lock_txt = "قفل شده" if st.session_state.failed_attempts >= 5 else f"{str(st.session_state.failed_attempts).translate(to_fa)} خطا"

    am1, am2, am3, am4 = st.columns(4)
    am1.metric("👥 کل دانش‌آموزان", f"{total_u_fa} نفر")
    am2.metric("📜 تعداد کل فعالیت‌ها", f"{total_logs_fa} مورد")
    am3.metric("💬 پیام‌های تابلو", f"{total_msgs_fa} پیام")
    am4.metric("🛡️ وضعیت قفل ورود", lock_txt)

    ad_tab1, ad_tab2, ad_tab3, ad_tab4 = st.tabs([
        "👁️ جدول کامل همه کاربران",
        "✏️ ویرایش اطلاعات هر دانش‌آموز",
        "📜 گزارش کامل فعالیت‌ها (چه کسی چه کرد)",
        "🗑️ حذف دانش‌آموز و مدیریت پیام‌ها"
    ])

    # --- تب ۱ مدیریت: جدول کامل همه دانش‌آموزان با رمز عبور و کد ملی ---
    with ad_tab1:
        st.markdown("### 👁️ لیست کامل اطلاعات تمام دانش‌آموزان ثبت‌شده")
        if len(st.session_state.names) == 0:
            st.markdown("<div class='custom-warn'>⚠️ هنوز هیچ دانش‌آموزی در لیست وجود ندارد.</div>", unsafe_allow_html=True)
        else:
            full_table = (
                "<div class='rtl-table-wrap'><table class='rtl-table'>"
                "<thead><tr><th>نام</th><th>نام پدر</th><th>کد ملی</th><th>سن</th><th>نام کاربری</th><th>رمز عبور</th><th>معدل</th><th>کلاس</th><th>تلفن ولی</th></tr></thead>"
                "<tbody>" + "".join(st.session_state.admin_rows) + "</tbody>"
                "</table></div>"
            )
            st.markdown(full_table, unsafe_allow_html=True)

            # مشاهده جزئیات تکمیلی یک دانش‌آموز انتخابی
            view_name = st.selectbox("🌿 مشاهده جزئیات کامل مهارت‌ها، هدف و شعار دانش‌آموز:", st.session_state.names, key="admin_view_sel")
            v_idx = st.session_state.names.index(view_name)
            v_skills = " ، ".join(st.session_state.skills_list[v_idx]) if len(st.session_state.skills_list[v_idx]) > 0 else "ثبت نشده"
            st.markdown(
                "<div class='info-box'>"
                f"<b>{st.session_state.avatars[v_idx]} {st.session_state.names[v_idx]}</b> | درس: {st.session_state.fav_subjects[v_idx]} | "
                f"ورزش: {st.session_state.sports[v_idx]} | هنر: {st.session_state.arts[v_idx]}<br>"
                f"🎯 هدف آینده: {st.session_state.goals[v_idx]}<br>"
                f"⭐ مهارت‌ها: {v_skills}<br>"
                f"💬 شعار: «{st.session_state.mottos[v_idx]}»"
                "</div>",
                unsafe_allow_html=True
            )

    # --- تب ۲ مدیریت: ویرایش کامل هر دانش‌آموز ---
    with ad_tab2:
        st.markdown("### ✏️ ویرایش تمام اطلاعات دانش‌آموز")
        if len(st.session_state.names) == 0:
            st.markdown("<div class='custom-warn'>⚠️ دانش‌آموزی برای ویرایش وجود ندارد.</div>", unsafe_allow_html=True)
        else:
            edit_target = st.selectbox("🌿 دانش‌آموز مورد نظر برای ویرایش را انتخاب کنید:", st.session_state.names, key="admin_edit_sel")
            e_idx = st.session_state.names.index(edit_target)

            ec1, ec2 = st.columns(2)
            with ec1:
                e_name = st.text_input("🌿 نام و نام خانوادگی:", value=st.session_state.names[e_idx], key=f"en_{e_idx}")
                e_nid = st.text_input("🌿 کد ملی:", value=st.session_state.national_ids[e_idx], key=f"enid_{e_idx}")
                e_age = st.text_input("🌿 سن:", value=str(st.session_state.ages[e_idx]), key=f"eage_{e_idx}")
                e_pwd = st.text_input("🌿 رمز عبور (حداکثر ۱۰ کاراکتر):", value=st.session_state.passwords[e_idx], key=f"epwd_{e_idx}")
                e_class = st.selectbox(
                    "🌿 کلاس:",
                    class_options,
                    index=class_options.index(st.session_state.classes[e_idx]) if st.session_state.classes[e_idx] in class_options else 0,
                    key=f"ecls_{e_idx}"
                )
                e_subject = st.selectbox(
                    "🌿 درس مورد علاقه:",
                    subject_options,
                    index=subject_options.index(st.session_state.fav_subjects[e_idx]) if st.session_state.fav_subjects[e_idx] in subject_options else 0,
                    key=f"esub_{e_idx}"
                )
                e_art = st.selectbox(
                    "🌿 رشته هنری:",
                    art_options,
                    index=art_options.index(st.session_state.arts[e_idx]) if st.session_state.arts[e_idx] in art_options else 0,
                    key=f"eart_{e_idx}"
                )

            with ec2:
                e_father = st.text_input("🌿 نام پدر:", value=st.session_state.fathers[e_idx], key=f"efath_{e_idx}")
                e_user = st.text_input("🌿 نام کاربری:", value=st.session_state.usernames[e_idx], key=f"eusr_{e_idx}")
                e_grade = st.text_input("🌿 معدل:", value=str(st.session_state.grades[e_idx]), key=f"egrd_{e_idx}")
                e_phone = st.text_input("🌿 شماره تماس ولی:", value=st.session_state.parent_phones[e_idx], key=f"ephn_{e_idx}")
                e_avatar = st.selectbox(
                    "🌿 آواتار:",
                    avatar_options,
                    index=avatar_options.index(st.session_state.avatars[e_idx]) if st.session_state.avatars[e_idx] in avatar_options else 0,
                    key=f"eav_{e_idx}"
                )
                e_sport = st.selectbox(
                    "🌿 رشته ورزشی:",
                    sport_options,
                    index=sport_options.index(st.session_state.sports[e_idx]) if st.session_state.sports[e_idx] in sport_options else 0,
                    key=f"espt_{e_idx}"
                )
                e_goal = st.text_input("🌿 هدف و شغل آینده:", value=st.session_state.goals[e_idx], key=f"egoal_{e_idx}")

            e_motto = st.text_input("🌿 شعار شخصی:", value=st.session_state.mottos[e_idx], key=f"emotto_{e_idx}")
            e_skills = st.multiselect("🌿 مهارت‌ها:", skill_options, default=st.session_state.skills_list[e_idx], key=f"esk_{e_idx}")

            if st.button("💾 ذخیره تغییرات دانش‌آموز", type="primary", use_container_width=True):
                c_name = e_name.strip().replace("<", "").replace(">", "")
                c_father = e_father.strip().replace("<", "").replace(">", "")
                c_nid = e_nid.strip().translate(to_en)
                c_user = e_user.strip().lower().translate(to_en)
                c_age = e_age.strip().translate(to_en)
                c_grade = e_grade.strip().translate(to_en)
                c_phone = e_phone.strip().translate(to_en)
                c_goal = e_goal.strip().replace("<", "").replace(">", "")
                c_motto = e_motto.strip().replace("<", "").replace(">", "")

                ed_errs = []
                if c_name == "" or c_father == "" or c_user == "" or e_pwd == "":
                    ed_errs.append("✖️ فیلدهای نام، نام پدر، نام کاربری و رمز عبور نمی‌توانند خالی باشند.")
                if not c_age.isdigit():
                    ed_errs.append("✖️ سن باید عدد صحیح باشد.")
                if c_grade == "" or c_grade.count(".") > 1 or not c_grade.replace(".", "", 1).isdigit():
                    ed_errs.append("✖️ معدل باید عدد معتبر باشد.")
                if len(e_pwd) > 10:
                    ed_errs.append("✖️ رمز عبور باید حداکثر ۱۰ کاراکتر باشد.")

                if len(ed_errs) > 0:
                    st.markdown("<div class='custom-warn'>" + "<br>".join(ed_errs) + "</div>", unsafe_allow_html=True)
                else:
                    old_name = st.session_state.names[e_idx]
                    # جایگزینی مقادیر جدید در تمام لیست‌های موازی در جایگاه e_idx
                    st.session_state.names[e_idx] = c_name
                    st.session_state.fathers[e_idx] = c_father
                    st.session_state.national_ids[e_idx] = c_nid
                    st.session_state.ages[e_idx] = int(c_age)
                    st.session_state.usernames[e_idx] = c_user
                    st.session_state.grades[e_idx] = float(c_grade)
                    st.session_state.passwords[e_idx] = e_pwd
                    st.session_state.classes[e_idx] = e_class
                    st.session_state.avatars[e_idx] = e_avatar
                    st.session_state.fav_subjects[e_idx] = e_subject
                    st.session_state.sports[e_idx] = e_sport
                    st.session_state.arts[e_idx] = e_art
                    st.session_state.skills_list[e_idx] = e_skills
                    st.session_state.parent_phones[e_idx] = c_phone
                    st.session_state.goals[e_idx] = c_goal
                    st.session_state.mottos[e_idx] = c_motto

                    # به‌روزرسانی ردیف جدول عمومی و جدول مدیریت در جایگاه e_idx
                    st.session_state.classmate_rows[e_idx] = f"<tr><td>{e_avatar} {c_name}</td><td>{e_class}</td><td>{e_subject}</td><td>{e_sport}</td><td>{e_art}</td></tr>"
                    st.session_state.admin_rows[e_idx] = (
                        f"<tr><td>{e_avatar} {c_name}</td><td>{c_father}</td><td>{c_nid.translate(to_fa)}</td>"
                        f"<td>{str(int(c_age)).translate(to_fa)}</td><td>{c_user}</td><td>{e_pwd}</td>"
                        f"<td>{f'{float(c_grade):g}'.translate(to_fa)}</td><td>{e_class}</td><td>{c_phone.translate(to_fa)}</td></tr>"
                    )

                    st.session_state.activity_logs.insert(
                        0,
                        f"<div class='log-card'>🕒 <b>[{now_fa}]</b> ✏️ مدیر (ss) اطلاعات دانش‌آموز «{old_name}» را ویرایش کرد (نام فعلی: «{c_name}»).</div>"
                    )
                    st.success("✅ تغییرات با موفقیت ذخیره شد!")
                    st.rerun()

    # --- تب ۳ مدیریت: گزارش کامل همه فعالیت‌های سایت ---
    with ad_tab3:
        st.markdown("### 📜 گزارش زنده تمام کارهایی که کاربران در سایت انجام داده‌اند")
        lc1, lc2 = st.columns(2)
        with lc1:
            if st.button("🔓 باز کردن قفل امنیتی ورود (ریست خطاها)", type="secondary", use_container_width=True):
                st.session_state.failed_attempts = 0
                st.session_state.activity_logs.insert(
                    0,
                    f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🔓 مدیر (ss) شمارنده خطاهای ورود را صفر کرد.</div>"
                )
                st.rerun()
        with lc2:
            if st.button("🧹 پاک کردن لیست تاریخچه فعالیت‌ها", type="secondary", use_container_width=True):
                st.session_state.activity_logs.clear()
                st.session_state.activity_logs.insert(
                    0,
                    f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🧹 تاریخچه فعالیت‌ها توسط مدیر (ss) پاک‌سازی شد.</div>"
                )
                st.rerun()

        st.markdown("".join(st.session_state.activity_logs), unsafe_allow_html=True)

    # --- تب ۴ مدیریت: حذف دانش‌آموز و مدیریت پیام‌های تابلو ---
    with ad_tab4:
        st.markdown("### 🗑️ حذف دانش‌آموز از سامانه")
        if len(st.session_state.names) == 0:
            st.markdown("<div class='custom-warn'>⚠️ دانش‌آموزی برای حذف وجود ندارد.</div>", unsafe_allow_html=True)
        else:
            del_target = st.selectbox("🌿 انتخاب دانش‌آموز برای حذف کامل:", st.session_state.names, key="admin_del_sel")
            if st.button("🗑️ حذف کامل این دانش‌آموز از همه لیست‌ها", type="primary"):
                d_idx = st.session_state.names.index(del_target)
                # حذف از همه لیست‌های موازی با متد لیست .pop()
                st.session_state.names.pop(d_idx)
                st.session_state.fathers.pop(d_idx)
                st.session_state.national_ids.pop(d_idx)
                st.session_state.ages.pop(d_idx)
                st.session_state.usernames.pop(d_idx)
                st.session_state.grades.pop(d_idx)
                st.session_state.passwords.pop(d_idx)
                st.session_state.classes.pop(d_idx)
                st.session_state.avatars.pop(d_idx)
                st.session_state.fav_subjects.pop(d_idx)
                st.session_state.sports.pop(d_idx)
                st.session_state.arts.pop(d_idx)
                st.session_state.skills_list.pop(d_idx)
                st.session_state.parent_phones.pop(d_idx)
                st.session_state.goals.pop(d_idx)
                st.session_state.mottos.pop(d_idx)
                st.session_state.classmate_rows.pop(d_idx)
                st.session_state.admin_rows.pop(d_idx)

                # اگر کاربری قبلاً لاگین بود برای جلوگیری از به هم خوردن اندیس خارج شود
                st.session_state.logged_in = False
                st.session_state.current_index = -1

                st.session_state.activity_logs.insert(
                    0,
                    f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🗑️ مدیر (ss) دانش‌آموز «{del_target}» را از سامانه حذف کرد.</div>"
                )
                st.success(f"✅ دانش‌آموز «{del_target}» با موفقیت حذف شد.")
                st.rerun()

        st.markdown("---")
        st.markdown("### 💬 مدیریت تابلوی پیام دانش‌آموزی")
        admin_notice = st.text_input("🌿 ارسال اطلاعیه رسمی مدیر روی تابلوی کلاس هفتم:", placeholder="👈 متن اطلاعیه مدیر را اینجا بنویسید...")
        mc1, mc2, mc3 = st.columns(3)
        with mc1:
            if st.button("📢 انتشار اطلاعیه مدیر", type="primary", use_container_width=True):
                clean_notice = admin_notice.strip().replace("<", "").replace(">", "")
                if clean_notice != "":
                    st.session_state.messages.insert(
                        0,
                        f"<div class='msg-card' style='background:#dcfce7;'><b style='color:#064e3b;'>👑 اطلاعیه رسمی مدیریت مکتب الامیر:</b><br>{clean_notice}</div>"
                    )
                    st.session_state.activity_logs.insert(
                        0,
                        f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 📢 مدیر (ss) یک اطلاعیه رسمی روی تابلو منتشر کرد.</div>"
                    )
                    st.rerun()
        with mc2:
            if st.button("🧹 حذف آخرین پیام تابلو", type="secondary", use_container_width=True):
                if len(st.session_state.messages) > 0:
                    st.session_state.messages.pop(0)
                    st.session_state.activity_logs.insert(
                        0,
                        f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🧹 مدیر (ss) جدیدترین پیام تابلو را حذف کرد.</div>"
                    )
                    st.rerun()
        with mc3:
            if st.button("🗑️ پاک کردن کل پیام‌های تابلو", type="secondary", use_container_width=True):
                st.session_state.messages.clear()
                st.session_state.activity_logs.insert(
                    0,
                    f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🗑️ مدیر (ss) تمام پیام‌های تابلو را پاک کرد.</div>"
                )
                st.rerun()

        if len(st.session_state.messages) > 0:
            st.markdown("".join(st.session_state.messages), unsafe_allow_html=True)
        else:
            st.info("تابلوی پیام در حال حاضر خالی است.")

# ==============================================================================
# ۶. بخش اول سامانه عادی: پیش از ورود (ثبت‌نام ۲ مرحله‌ای + ورود امنیتی)
# ==============================================================================
elif not st.session_state.logged_in:

    col_tab1, col_tab2 = st.columns(2)
    with col_tab1:
        reg_type = "primary" if st.session_state.active_tab == "register" else "secondary"
        if st.button("📝 کاربر جدید (ثبت‌نام)", type=reg_type, use_container_width=True):
            st.session_state.active_tab = "register"
            st.rerun()

    with col_tab2:
        login_type = "primary" if st.session_state.active_tab == "login" else "secondary"
        if st.button("🔐 ورود به حساب کاربری", type=login_type, use_container_width=True):
            st.session_state.active_tab = "login"
            st.rerun()

    st.write("")

    # --------------------------------------------------------------------------
    # تب اول: ثبت‌نام چندمرحله‌ای
    # --------------------------------------------------------------------------
    if st.session_state.active_tab == "register":

        if st.session_state.reg_step == 1:
            st.markdown("### 🚩 مرحله ۱ از ۲: اطلاعات هویتی و امنیتی")
            st.progress(50)
            st.markdown(
                "<div class='input-guide'>✍️ <b>راهنما:</b> اطلاعات خود را داخل <b>کادرهای سفید با حاشیه سبز تیره</b> وارد کنید (اعداد فارسی و انگلیسی هر دو پذیرفته می‌شوند).</div>",
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)
            with col1:
                name_in = st.text_input(
                    "🌿 نام و نام خانوادگی (اینجا وارد کنید):",
                    value=st.session_state.temp_name,
                    placeholder="👈 داخل این کادر بنویسید: مثلاً محمد مهدی احمدی"
                )
                nid_in = st.text_input(
                    "🌿 کد ملی ۱۰ رقمی (اینجا وارد کنید):",
                    value=st.session_state.temp_nid,
                    placeholder="👈 داخل این کادر ۱۰ رقم بزنید: مثلاً ۰۰۲۳۴۵۶۷۸۹"
                )
                age_in = st.text_input(
                    "🌿 سن دانش‌آموز — مجاز ۱۲ تا ۱۵ سال (اینجا وارد کنید):",
                    value=st.session_state.temp_age_txt,
                    placeholder="👈 داخل این کادر عدد بنویسید: مثلاً ۱۳"
                )
                pwd_in = st.text_input(
                    "🌿 رمز عبور — حداکثر ۱۰ کاراکتر (اینجا وارد کنید):",
                    type="password",
                    placeholder="👈 داخل این کادر رمز دلخواه بزنید (حداکثر ۱۰ کاراکتر)"
                )

            with col2:
                father_in = st.text_input(
                    "🌿 نام پدر (اینجا وارد کنید):",
                    value=st.session_state.temp_father,
                    placeholder="👈 داخل این کادر بنویسید: مثلاً رضا"
                )
                username_in = st.text_input(
                    "🌿 نام کاربری — حروف و عدد بدون فاصله (اینجا وارد کنید):",
                    value=st.session_state.temp_username,
                    placeholder="👈 داخل این کادر بنویسید: مثلاً mahdi_701"
                )
                grade_in = st.text_input(
                    "🌿 معدل سال پیش — ۰ تا ۲۰ اعشاری مجاز (اینجا وارد کنید):",
                    value=st.session_state.temp_grade_txt,
                    placeholder="👈 داخل این کادر بنویسید: مثلاً ۱۹/۵ یا ۱۹.۵"
                )
                pwd2_in = st.text_input(
                    "🌿 تکرار رمز عبور (اینجا دوباره وارد کنید):",
                    type="password",
                    placeholder="👈 دقیقاً همان رمز عبور بالا را اینجا تکرار کنید"
                )

            if st.button("ادامه به مرحله ۲ (اطلاعات تکمیلی) ⬅️", type="primary", use_container_width=True):
                errors = []

                clean_name = name_in.strip().replace("<", "").replace(">", "")
                clean_father = father_in.strip().replace("<", "").replace(">", "")
                clean_username = username_in.strip().lower().translate(to_en)
                clean_nid = nid_in.strip().translate(to_en)
                clean_age = age_in.strip().translate(to_en)
                clean_grade = grade_in.strip().translate(to_en)

                if clean_name == "":
                    errors.append("✖️ نام و نام خانوادگی نمی‌تواند خالی باشد.")
                elif not clean_name.replace(" ", "").replace("\u200c", "").isalpha():
                    errors.append("✖️ نام و نام خانوادگی نباید شامل عدد یا علامت خاص باشد.")

                if clean_father == "":
                    errors.append("✖️ نام پدر نمی‌تواند خالی باشد.")
                elif not clean_father.replace(" ", "").replace("\u200c", "").isalpha():
                    errors.append("✖️ نام پدر نباید شامل عدد یا علامت خاص باشد.")

                if len(clean_nid) != 10 or not clean_nid.isdigit():
                    errors.append("✖️ کد ملی باید دقیقاً ۱۰ رقم و فقط شامل عدد باشد.")
                elif clean_nid in st.session_state.national_ids:
                    errors.append("✖️ این کد ملی قبلاً در سامانه مکتب الامیر ثبت شده است!")

                if clean_username == "":
                    errors.append("✖️ نام کاربری نمی‌تواند خالی باشد.")
                elif " " in clean_username:
                    errors.append("✖️ نام کاربری نباید دارای فاصله باشد.")
                elif clean_username in st.session_state.usernames:
                    errors.append("✖️ این نام کاربری قبلاً انتخاب شده است؛ نام کاربری دیگری وارد کنید.")

                age_val = 0
                if not clean_age.isdigit():
                    errors.append("✖️ سن باید به صورت عدد صحیح وارد شود (مثلاً ۱۳).")
                else:
                    age_val = int(clean_age)
                    if age_val < 12 or age_val > 15:
                        errors.append("✖️ سن مجاز برای پایه هفتم (متوسطه اول) بین ۱۲ تا ۱۵ سال است.")

                grade_val = 0.0
                if clean_grade == "" or clean_grade.count(".") > 1 or not clean_grade.replace(".", "", 1).isdigit():
                    errors.append("✖️ معدل سال پیش باید عدد معتبر بین ۰ تا ۲۰ باشد (مثلاً ۱۹/۵).")
                else:
                    grade_val = float(clean_grade)
                    if grade_val < 0 or grade_val > 20:
                        errors.append("✖️ معدل سال پیش باید عددی بین ۰ تا ۲۰ باشد.")

                if pwd_in == "":
                    errors.append("✖️ رمز عبور را وارد کنید.")
                elif len(pwd_in) > 10:
                    len_fa = str(len(pwd_in)).translate(to_fa)
                    errors.append(f"✖️ رمز عبور باید حداکثر ۱۰ کاراکتر باشد! (طول فعلی شما: {len_fa} کاراکتر)")
                elif pwd_in != pwd2_in:
                    errors.append("✖️ رمز عبور و تکرار آن با هم مطابقت ندارند.")

                if len(errors) > 0:
                    st.markdown("<div class='custom-warn'>" + "<br>".join(errors) + "</div>", unsafe_allow_html=True)
                else:
                    st.session_state.temp_name = clean_name
                    st.session_state.temp_father = clean_father
                    st.session_state.temp_nid = clean_nid
                    st.session_state.temp_age_txt = age_in.strip()
                    st.session_state.temp_grade_txt = grade_in.strip()
                    st.session_state.temp_age = age_val
                    st.session_state.temp_grade = grade_val
                    st.session_state.temp_username = clean_username
                    st.session_state.temp_password = pwd_in
                    st.session_state.reg_step = 2
                    st.session_state.activity_logs.insert(
                        0,
                        f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 📝 «{clean_name}» مرحله ۱ ثبت‌نام را با موفقیت رد کرد.</div>"
                    )
                    st.rerun()

        # --- مرحله ۲ ثبت‌نام ---
        elif st.session_state.reg_step == 2:
            st.markdown("### 🌟 مرحله ۲ از ۲: تکمیل پرونده و اطلاعات دانش‌آموزی (پایه هفتم)")
            st.progress(100)
            st.markdown(
                f"<div class='input-guide'>✍️ در حال تکمیل پرونده برای <b>{st.session_state.temp_name}</b> — موارد زیر را در کادرهای سفید تکمیل کنید.</div>",
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)
            with col1:
                class_in = st.selectbox("🌿 انتخاب کلاس پایه هفتم (از این کادر انتخاب کنید):", class_options)
                avatar_in = st.selectbox("🌿 انتخاب آواتار کارت دانش‌آموزی (از این کادر انتخاب کنید):", avatar_options)
                subject_in = st.selectbox("🌿 درس مورد علاقه (از این کادر انتخاب کنید):", subject_options)
                sport_in = st.selectbox("🌿 رشته ورزشی مورد علاقه (از این کادر انتخاب کنید):", sport_options)

            with col2:
                art_in = st.selectbox("🌿 رشته هنری یا مهارتی (از این کادر انتخاب کنید):", art_options)
                phone_in = st.text_input(
                    "🌿 شماره تماس ولی — ۱۱ رقم با ۰۹ (اینجا وارد کنید):",
                    placeholder="👈 داخل این کادر بزنید: مثلاً ۰۹۱۲۳۴۵۶۷۸۹"
                )
                goal_in = st.text_input(
                    "🌿 شغل آینده یا هدف اصلی شما (اینجا وارد کنید):",
                    placeholder="👈 داخل این کادر بنویسید: مثلاً برنامه‌نویس، پزشک، خلبان..."
                )
                motto_in = st.text_input(
                    "🌿 شعار شخصی برای کارت دانش‌آموزی (اینجا وارد کنید):",
                    placeholder="👈 داخل این کادر یک جمله انگیزشی بنویسید"
                )

            skills_in = st.multiselect("🌿 مهارت‌ها و علاقه‌مندی‌های چندتایی (می‌توانید چند گزینه انتخاب کنید):", skill_options)

            btn_col1, btn_col2 = st.columns([1, 2])
            with btn_col1:
                if st.button("➡️ بازگشت به مرحله ۱", type="secondary", use_container_width=True):
                    st.session_state.reg_step = 1
                    st.rerun()

            with btn_col2:
                if st.button("✅ ثبت نهایی و انتقال خودکار به صفحه ورود", type="primary", use_container_width=True):
                    errors_step2 = []

                    clean_phone = phone_in.strip().translate(to_en)
                    clean_goal = goal_in.strip().replace("<", "").replace(">", "")
                    clean_motto = motto_in.strip().replace("<", "").replace(">", "")

                    if len(clean_phone) != 11 or not clean_phone.isdigit() or not clean_phone.startswith("09"):
                        errors_step2.append("✖️ شماره تماس ولی باید ۱۱ رقم، تماماً عددی و با ۰۹ شروع شود.")

                    if clean_goal == "":
                        errors_step2.append("✖️ لطفاً شغل آینده یا هدف خود را وارد کنید.")

                    if clean_motto == "":
                        clean_motto = "دانش‌آموز پرتلاش پایه هفتم مکتب الامیر"

                    if len(errors_step2) > 0:
                        st.markdown("<div class='custom-warn'>" + "<br>".join(errors_step2) + "</div>", unsafe_allow_html=True)
                    else:
                        st.session_state.names.append(st.session_state.temp_name)
                        st.session_state.fathers.append(st.session_state.temp_father)
                        st.session_state.national_ids.append(st.session_state.temp_nid)
                        st.session_state.ages.append(st.session_state.temp_age)
                        st.session_state.usernames.append(st.session_state.temp_username)
                        st.session_state.grades.append(st.session_state.temp_grade)
                        st.session_state.passwords.append(st.session_state.temp_password)

                        st.session_state.classes.append(class_in)
                        st.session_state.avatars.append(avatar_in)
                        st.session_state.fav_subjects.append(subject_in)
                        st.session_state.sports.append(sport_in)
                        st.session_state.arts.append(art_in)
                        st.session_state.skills_list.append(skills_in)
                        st.session_state.parent_phones.append(clean_phone)
                        st.session_state.goals.append(clean_goal)
                        st.session_state.mottos.append(clean_motto)

                        new_row = f"<tr><td>{avatar_in} {st.session_state.temp_name}</td><td>{class_in}</td><td>{subject_in}</td><td>{sport_in}</td><td>{art_in}</td></tr>"
                        st.session_state.classmate_rows.append(new_row)

                        new_admin_row = (
                            f"<tr><td>{avatar_in} {st.session_state.temp_name}</td><td>{st.session_state.temp_father}</td>"
                            f"<td>{st.session_state.temp_nid.translate(to_fa)}</td><td>{str(st.session_state.temp_age).translate(to_fa)}</td>"
                            f"<td>{st.session_state.temp_username}</td><td>{st.session_state.temp_password}</td>"
                            f"<td>{f'{st.session_state.temp_grade:g}'.translate(to_fa)}</td><td>{class_in}</td><td>{clean_phone.translate(to_fa)}</td></tr>"
                        )
                        st.session_state.admin_rows.append(new_admin_row)

                        st.session_state.activity_logs.insert(
                            0,
                            f"<div class='log-card'>🕒 <b>[{now_fa}]</b> ✅ دانش‌آموز جدید «{st.session_state.temp_name}» (نام کاربری: {st.session_state.temp_username} — کلاس: {class_in}) ثبت‌نام کامل کرد.</div>"
                        )

                        st.session_state.just_registered = f"ثبت‌نام «{st.session_state.temp_name}» با موفقیت انجام شد! حالا با نام کاربری «{st.session_state.temp_username}» یا کد ملی خود وارد شوید."
                        st.session_state.reg_step = 1
                        st.session_state.temp_name = ""
                        st.session_state.temp_father = ""
                        st.session_state.temp_nid = ""
                        st.session_state.temp_age_txt = ""
                        st.session_state.temp_grade_txt = ""
                        st.session_state.temp_username = ""
                        st.session_state.temp_password = ""
                        st.session_state.active_tab = "login"
                        st.rerun()

    # --------------------------------------------------------------------------
    # تب دوم: ورود به حساب کاربری
    # --------------------------------------------------------------------------
    elif st.session_state.active_tab == "login":
        st.markdown("### 🔐 ورود به پنل دانش‌آموزی مکتب الامیر")

        if st.session_state.just_registered != "":
            st.success("🎉 " + st.session_state.just_registered)
            st.session_state.just_registered = ""

        if st.session_state.failed_attempts >= 5:
            st.markdown("<div class='custom-warn'>🔒 <b>قفل امنیتی فعال شد!</b> به دلیل ۵ بار تلاش ناموفق، امکان ورود موقتاً مسدود شده است.</div>", unsafe_allow_html=True)
            with st.expander("🔑 بازگشایی قفل توسط دبیر / مدیر سامانه (برای تست)"):
                if st.button("ریست کردن شمارنده تلاش‌های ناموفق"):
                    st.session_state.failed_attempts = 0
                    st.session_state.activity_logs.insert(
                        0,
                        f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🔓 قفل امنیتی ورود ریست شد.</div>"
                    )
                    st.rerun()
        else:
            remaining_fa = str(5 - st.session_state.failed_attempts).translate(to_fa)
            st.markdown(
                f"<div class='input-guide'>🛡️ سیستم حفاظت فعال است — تعداد تلاش مجاز باقی‌مانده: <b>{remaining_fa} از ۵</b><br>✍️ نام کاربری (یا کد ملی) و رمز عبور را داخل کادرهای سفید زیر وارد کنید.</div>",
                unsafe_allow_html=True
            )

            login_id_in = st.text_input(
                "🌿 نام کاربری یا کد ملی (اینجا وارد کنید):",
                placeholder="👈 داخل این کادر نام کاربری یا کد ملی ۱۰ رقمی را بنویسید"
            )
            login_pwd_in = st.text_input(
                "🌿 رمز عبور (اینجا وارد کنید):",
                type="password",
                placeholder="👈 داخل این کادر رمز عبور خود را بنویسید"
            )

            if st.button("🚀 ورود به پنل دانش‌آموزی", type="primary", use_container_width=True):
                clean_login = login_id_in.strip().lower().translate(to_en)

                if clean_login == "" or login_pwd_in == "":
                    st.markdown("<div class='custom-warn'>⚠️ لطفاً هر دو کادر (شناسه و رمز عبور) را پر کنید.</div>", unsafe_allow_html=True)
                else:
                    found_index = -1
                    if clean_login in st.session_state.usernames:
                        found_index = st.session_state.usernames.index(clean_login)
                    elif clean_login in st.session_state.national_ids:
                        found_index = st.session_state.national_ids.index(clean_login)

                    if found_index == -1:
                        st.session_state.failed_attempts = st.session_state.failed_attempts + 1
                        left_fa = str(5 - st.session_state.failed_attempts).translate(to_fa)
                        st.session_state.activity_logs.insert(
                            0,
                            f"<div class='log-card'>🕒 <b>[{now_fa}]</b> ⚠️ تلاش ناموفق ورود: شناسه «{clean_login.replace('<', '').replace('>', '')}» یافت نشد.</div>"
                        )
                        st.markdown(f"<div class='custom-warn'>✖️ کاربری با این نام کاربری یا کد ملی یافت نشد! (تلاش باقی‌مانده: {left_fa})</div>", unsafe_allow_html=True)
                        if st.session_state.failed_attempts >= 5:
                            st.session_state.activity_logs.insert(
                                0,
                                f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🔒 قفل امنیتی ورود پس از ۵ بار خطا فعال شد.</div>"
                            )
                            st.rerun()
                    elif st.session_state.passwords[found_index] != login_pwd_in:
                        st.session_state.failed_attempts = st.session_state.failed_attempts + 1
                        left_fa = str(5 - st.session_state.failed_attempts).translate(to_fa)
                        st.session_state.activity_logs.insert(
                            0,
                            f"<div class='log-card'>🕒 <b>[{now_fa}]</b> ⚠️ تلاش ناموفق ورود با رمز اشتباه برای «{st.session_state.names[found_index]}».</div>"
                        )
                        st.markdown(f"<div class='custom-warn'>✖️ رمز عبور واردشده اشتباه است! (تلاش باقی‌مانده: {left_fa})</div>", unsafe_allow_html=True)
                        if st.session_state.failed_attempts >= 5:
                            st.session_state.activity_logs.insert(
                                0,
                                f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🔒 قفل امنیتی ورود پس از ۵ بار خطا فعال شد.</div>"
                            )
                            st.rerun()
                    else:
                        st.session_state.logged_in = True
                        st.session_state.current_index = found_index
                        st.session_state.failed_attempts = 0
                        st.session_state.activity_logs.insert(
                            0,
                            f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🔓 ورود موفق دانش‌آموز «{st.session_state.names[found_index]}» به پنل کاربری.</div>"
                        )
                        st.rerun()

        with st.expander("💡 مشاهده حساب‌های نمونه از پیش ثبت‌شده برای تست سریع"):
            st.markdown(
                "- **دانش‌آموز ۱:** نام کاربری `amir1405` (یا کد ملی `۰۰۱۱۲۲۳۳۴۴`) | رمز عبور: `123456`\n"
                "- **دانش‌آموز ۲:** نام کاربری `hossein7` (یا کد ملی `۰۰۵۵۶۶۷۷۸۸`) | رمز عبور: `778899`"
            )

# ==============================================================================
# ۷. بخش دوم سامانه عادی: پنل اختصاصی دانش‌آموز پس از ورود موفق
# ==============================================================================
else:
    idx = st.session_state.current_index
    my_name = st.session_state.names[idx]
    my_father = st.session_state.fathers[idx]
    my_nid_fa = st.session_state.national_ids[idx].translate(to_fa)
    my_age_fa = str(st.session_state.ages[idx]).translate(to_fa)
    my_username = st.session_state.usernames[idx]
    my_grade = st.session_state.grades[idx]
    my_grade_fa = f"{my_grade:g}".translate(to_fa)
    my_class = st.session_state.classes[idx]
    my_avatar = st.session_state.avatars[idx]
    my_subject = st.session_state.fav_subjects[idx]
    my_sport = st.session_state.sports[idx]
    my_art = st.session_state.arts[idx]
    my_skills = st.session_state.skills_list[idx]
    my_phone_fa = st.session_state.parent_phones[idx].translate(to_fa)
    my_goal = st.session_state.goals[idx]
    my_motto = st.session_state.mottos[idx]

    if my_grade >= 18:
        grade_status = "🏆 شاگرد ممتاز"
        grade_msg = "آفرین! عملکرد تحصیلی فوق‌العاده‌ای داشتی، همین مسیر طلایی رو ادامه بده."
    elif my_grade >= 15:
        grade_status = "⭐ خوب و پرتلاش"
        grade_msg = "خیلی خوبه! با کمی تمرین بیشتر خیلی راحت به سطح ممتاز می‌رسی."
    else:
        grade_status = "📚 نیازمند تلاش بیشتر"
        grade_msg = "تو توانایی خیلی بالایی داری؛ با برنامه‌ریزی منظم امسال می‌تونی بترکونی!"

    sorted_grades = sorted(st.session_state.grades, reverse=True)
    my_rank_fa = str(sorted_grades.index(my_grade) + 1).translate(to_fa)
    total_students_fa = str(len(st.session_state.names)).translate(to_fa)

    if len(my_skills) > 0:
        skills_text = " ، ".join(my_skills)
    else:
        skills_text = "مهارتی ثبت نشده"

    top_c1, top_c2 = st.columns([4, 1])
    with top_c1:
        st.markdown(f"## {my_avatar} خوش آمدی، {my_name}!")
        st.markdown(f"کلاس: **{my_class}** | وضعیت معدل: **{grade_status}** | رتبه معدل در پایه هفتم: **{my_rank_fa} از {total_students_fa}**")
    with top_c2:
        if st.button("🚪 خروج از حساب", type="primary", use_container_width=True):
            st.session_state.activity_logs.insert(
                0,
                f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 🚪 دانش‌آموز «{my_name}» از حساب کاربری خارج شد.</div>"
            )
            st.session_state.logged_in = False
            st.session_state.current_index = -1
            st.session_state.active_tab = "login"
            st.rerun()

    st.success(grade_msg)

    p_tab1, p_tab2, p_tab3, p_tab4 = st.tabs([
        "🪪 کارت دانش‌آموزی اختصاصی",
        "📊 آمار، رتبه و اعلانات",
        "👥 هم‌کلاسی‌ها و جستجو",
        "💬 تابلوی پیام پایه هفتم"
    ])

    # تب ۱: کارت دانش‌آموزی اختصاصی
    with p_tab1:
        card_html = (
            "<div class='id-card'>"
            "<div class='id-card-top'>"
            "<div>"
            f"<div style='font-size:26px; color:#163b2a;'>{my_avatar} {my_name}</div>"
            f"<div style='color:#2c6e50; font-size:16px; margin-top:4px;'>دبیرستان دوره اول مکتب الامیر — {my_class}</div>"
            "</div>"
            "<div>"
            f"<span class='badge-green'>{grade_status}</span> "
            f"<span class='badge-mint'>رتبه {my_rank_fa} در پایه</span>"
            "</div>"
            "</div>"
            "<div style='display:grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap:12px;'>"
            f"<div class='info-box'>👤 <b>نام پدر:</b> {my_father}</div>"
            f"<div class='info-box'>🆔 <b>کد ملی:</b> {my_nid_fa}</div>"
            f"<div class='info-box'>🎂 <b>سن:</b> {my_age_fa} سال (پایه هفتم)</div>"
            f"<div class='info-box'>📛 <b>نام کاربری:</b> {my_username}</div>"
            f"<div class='info-box'>📈 <b>معدل سال پیش:</b> {my_grade_fa} از ۲۰</div>"
            f"<div class='info-box'>📞 <b>تماس ولی:</b> {my_phone_fa}</div>"
            f"<div class='info-box'>📘 <b>درس مورد علاقه:</b> {my_subject}</div>"
            f"<div class='info-box'>⚽ <b>رشته ورزشی:</b> {my_sport}</div>"
            f"<div class='info-box'>🎨 <b>رشته هنری / مهارتی:</b> {my_art}</div>"
            f"<div class='info-box'>🎯 <b>هدف و شغل آینده:</b> {my_goal}</div>"
            "</div>"
            f"<div class='info-box' style='margin-top:8px;'>⭐ <b>مهارت‌ها و علاقه‌مندی‌ها:</b> {skills_text}</div>"
            f"<div class='info-box' style='border-right-color:#059669;'>💬 <b>شعار شخصی:</b> «{my_motto}»</div>"
            "</div>"
        )
        st.markdown(card_html, unsafe_allow_html=True)

    # تب ۲: آمار، رتبه و اعلانات
    with p_tab2:
        st.markdown("### 📊 آمار زنده پایه هفتم مکتب الامیر")

        avg_val = round(sum(st.session_state.grades) / len(st.session_state.grades), 2)
        avg_school_fa = f"{avg_val:g}".translate(to_fa)
        best_grade_fa = f"{max(st.session_state.grades):g}".translate(to_fa)
        count_a_fa = str(st.session_state.classes.count("هفتم الف - شهید متین نجار")).translate(to_fa)
        count_b_fa = str(st.session_state.classes.count("هفتم ب - شهید مجید تجن جاری")).translate(to_fa)

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("👥 کل دانش‌آموزان", f"{total_students_fa} نفر")
        m2.metric("🏅 رتبه معدل شما", f"{my_rank_fa} از {total_students_fa}")
        m3.metric("📈 میانگین معدل پایه", avg_school_fa)
        m4.metric("🌟 بالاترین معدل", best_grade_fa)

        st.markdown(
            "<div class='info-box' style='margin-top:14px;'>"
            "🏫 <b>تعداد نفرات به تفکیک کلاس:</b><br>"
            f"• کلاس <b>هفتم الف - شهید متین نجار</b>: {count_a_fa} دانش‌آموز<br>"
            f"• کلاس <b>هفتم ب - شهید مجید تجن جاری</b>: {count_b_fa} دانش‌آموز"
            "</div>",
            unsafe_allow_html=True
        )

        st.markdown("### 📢 اعلانات رسمی پایه هفتم مکتب الامیر")
        st.markdown(
            "<div class='info-box'>🌿 <b>المپیاد و جشنواره پایتون پایه هفتم:</b> دانش‌آموزان علاقه‌مند کلاس‌های شهید متین نجار و شهید مجید تجن جاری پروژه‌های خود را تا پایان ماه تحویل دبیر کامپیوتر دهند.</div>"
            "<div class='info-box'>⚽ <b>مسابقات فوتسال درون‌مدرسه‌ای:</b> بازی دوستانه بین هفتم الف (شهید متین نجار) و هفتم ب (شهید مجید تجن جاری) روز چهارشنبه در حیاط مدرسه برگزار می‌شود.</div>"
            "<div class='info-box'>📚 <b>تقدیر از شاگردان ممتاز:</b> دانش‌آموزانی که معدل بالای ۱۸ دارند در مراسم صبحگاه هفته آینده لوح تقدیر دریافت می‌کنند.</div>",
            unsafe_allow_html=True
        )

    # تب ۳: هم‌کلاسی‌ها و جستجو
    with p_tab3:
        st.markdown("### 👥 هم‌کلاسی‌های ثبت‌نام‌شده در پایه هفتم")
        st.caption("🔒 برای حفظ حریم خصوصی، رمز عبور، کد ملی و شماره تماس در این بخش نمایش داده نمی‌شود.")

        table_html = (
            "<div class='rtl-table-wrap'><table class='rtl-table'>"
            "<thead><tr><th>نام دانش‌آموز</th><th>کلاس</th><th>درس مورد علاقه</th><th>ورزش</th><th>هنر / مهارت</th></tr></thead>"
            "<tbody>" + "".join(st.session_state.classmate_rows) + "</tbody>"
            "</table></div>"
        )
        st.markdown(table_html, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 🔍 جستجو و مشاهده پروفایل عمومی هم‌کلاسی")

        search_box = st.text_input(
            "🌿 جستجوی دقیق نام هم‌کلاسی (اینجا وارد کنید):",
            placeholder="👈 نام کامل هم‌کلاسی را داخل این کادر بنویسید"
        )
        selected_mate = st.selectbox(
            "🌿 یا انتخاب سریع هم‌کلاسی از این کادر:",
            st.session_state.names
        )

        clean_search = search_box.strip()
        if clean_search != "":
            if clean_search in st.session_state.names:
                mate_idx = st.session_state.names.index(clean_search)
            else:
                st.markdown("<div class='custom-warn'>⚠️ هم‌کلاسی با این نام دقیق پیدا نشد! می‌توانید از کادر انتخاب سریع استفاده کنید.</div>", unsafe_allow_html=True)
                mate_idx = -1
        else:
            mate_idx = st.session_state.names.index(selected_mate)

        if mate_idx != -1:
            mate_skills = st.session_state.skills_list[mate_idx]
            mate_skills_txt = " ، ".join(mate_skills) if len(mate_skills) > 0 else "ثبت نشده"
            mate_card = (
                "<div class='info-box'>"
                f"<div style='font-size:22px; color:#163b2a;'>{st.session_state.avatars[mate_idx]} {st.session_state.names[mate_idx]}</div>"
                f"<div style='color:#2c6e50; font-size:16px; margin-bottom:10px;'>{st.session_state.classes[mate_idx]}</div>"
                f"📘 <b>درس مورد علاقه:</b> {st.session_state.fav_subjects[mate_idx]} &nbsp;|&nbsp; "
                f"⚽ <b>ورزش:</b> {st.session_state.sports[mate_idx]} &nbsp;|&nbsp; "
                f"🎨 <b>هنر:</b> {st.session_state.arts[mate_idx]}<br>"
                f"🎯 <b>هدف آینده:</b> {st.session_state.goals[mate_idx]}<br>"
                f"⭐ <b>مهارت‌ها:</b> {mate_skills_txt}<br>"
                f"💬 <b>شعار:</b> «{st.session_state.mottos[mate_idx]}»"
                "</div>"
            )
            st.markdown(mate_card, unsafe_allow_html=True)

    # تب ۴: تابلوی پیام دانش‌آموزی
    with p_tab4:
        st.markdown("### 💬 تابلوی پیام دانش‌آموزان پایه هفتم")
        new_msg = st.text_input(
            "🌿 پیام خود را اینجا وارد کنید:",
            placeholder="👈 داخل این کادر یک پیام کوتاه برای بچه‌های هفتم بنویسید (حداکثر ۲۰۰ کاراکتر)"
        )

        if st.button("📨 ارسال پیام روی تابلو", type="primary"):
            clean_msg = new_msg.strip().replace("<", "").replace(">", "")
            if clean_msg == "":
                st.markdown("<div class='custom-warn'>⚠️ متن پیام نمی‌تواند خالی باشد.</div>", unsafe_allow_html=True)
            elif len(clean_msg) > 200:
                st.markdown("<div class='custom-warn'>⚠️ پیام شما نباید بیشتر از ۲۰۰ کاراکتر باشد.</div>", unsafe_allow_html=True)
            else:
                msg_html = f"<div class='msg-card'><b style='color:#1b4733;'>{my_avatar} {my_name} ({my_class}):</b><br>{clean_msg}</div>"
                st.session_state.messages.insert(0, msg_html)
                st.session_state.activity_logs.insert(
                    0,
                    f"<div class='log-card'>🕒 <b>[{now_fa}]</b> 💬 «{my_name}» پیام جدیدی روی تابلو ثبت کرد: «{clean_msg}»</div>"
                )
                st.success("✅ پیام شما روی تابلو ثبت شد!")
                st.rerun()

        st.markdown("---")
        if len(st.session_state.messages) > 0:
            st.markdown("".join(st.session_state.messages), unsafe_allow_html=True)
        else:
            st.info("هنوز پیامی روی تابلو ثبت نشده است.")

st.markdown(
    "<div style='direction:rtl; text-align:center; margin-top:24px; padding:14px; border-radius:14px; "
    "background:#dcfce7; color:#064e3b; font-weight:700;'>ساخته‌شده توسط صدرا فاطمیان — مدرسه مکتب الامیر</div>",
    unsafe_allow_html=True
)
