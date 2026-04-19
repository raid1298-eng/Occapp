import streamlit as st
import pandas as pd
import datetime

# إعدادات صفحة التطبيق لتناسب الجوال
st.set_page_config(page_title="محلل عقود الخيارات OCC", page_icon="📊", layout="centered")

st.title("📊 تطبيق تحليل الأوبن إنترست - The OCC")
st.markdown("---")

# 1. قسم المفكرة: حفظ الشركات التي تتابعها أسبوعياً
st.header("📝 قائمة الشركات المتابعة")
st.write("اكتب رموز الشركات هنا (كل رمز في سطر)، وسيحفظها التطبيق تلقائياً:")

# نستخدم session_state لحفظ الشركات حتى لو تحدثت الصفحة
if 'ticker_list' not in st.session_state:
    st.session_state['ticker_list'] = "AAPL\nTSLA\nMSFT" # أمثلة مبدئية

tickers_input = st.text_area("رموز الشركات:", st.session_state['ticker_list'], height=100)
st.session_state['ticker_list'] = tickers_input

# تنظيف المدخلات وتجهيزها كقائمة خيارات
tickers = [t.strip().upper() for t in tickers_input.split('\n') if t.strip()]

st.markdown("---")

# 2. قسم سحب البيانات من موقع The OCC
st.header("📅 استخراج البيانات من OCC")

col1, col2 = st.columns(2)
with col1:
    selected_ticker = st.selectbox("اختر الشركة:", tickers)
with col2:
    # تحديد تاريخ الانتهاء (مثل يوم 17 أو 24 اللي ذكرتها)
    expiry_date = st.date_input("تاريخ الانتهاء (Expiry Date):")

# دالة وهمية لمحاكاة سحب البيانات (هنا سيتم برمجة سحب البيانات الفعلي لاحقاً)
def scrape_occ_data(ticker, date):
    # ملاحظة: سيتم استبدال هذا الجزء بكود السحب الفعلي باستخدام مكتبات requests/BeautifulSoup
    # هذا الجدول فقط ليوضح لك كيف سيظهر الشكل النهائي في الآيفون
    mock_data = {
        'Strike': [150.0, 152.5, 155.0, 157.5, 160.0],
        'Call Open Interest': [12500, 3400, 8900, 1200, 15000],
        'Put Open Interest': [8000, 1500, 4200, 600, 20000]
    }
    return pd.DataFrame(mock_data)

if st.button("📥 سحب البيانات وعرض السترايكات", use_container_width=True):
    with st.spinner('جاري الاتصال بموقع The OCC...'):
        # استدعاء دالة السحب
        df_new = scrape_occ_data(selected_ticker, expiry_date)
        st.success(f"تم سحب بيانات {selected_ticker} لتاريخ {expiry_date} بنجاح!")
        
        # عرض البيانات كجدول يسهل تصفحه بالجوال
        st.dataframe(df_new, use_container_width=True)

st.markdown("---")

# 3. قسم مقارنة البيانات مع ملف الإكسل القديم
st.header("🔄 مقارنة البيانات")
st.write("ارفع ملف الإكسل السابق الخاص بك لمقارنة الأوبن إنترست القديم بالجديد:")
uploaded_file = st.file_uploader("اختر ملف الإكسل (Excel)", type=["xlsx", "xls", "csv"])

if uploaded_file is not None:
    st.info("تم رفع الملف! (في الخطوة القادمة سنقوم ببرمجة دمج هذا الملف مع البيانات المسحوبة لاستخراج الفروقات)")
