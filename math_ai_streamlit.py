import streamlit as st

# عنوان البرنامج
st.title("برنامج Math AI 🔢")

# قسم لإدخال البيانات
st.header("إدخال البيانات")

# ترتيب الأعمدة للرقمين
col1, col2 = st.columns(2)
num1 = col1.number_input("الرقم الأول:", value=0)
num2 = col2.number_input("الرقم الثاني:", value=0)

# اختيار العملية
operation = st.selectbox("اختر العملية:", ["جمع", "طرح", "ضرب", "قسمة"])

# سجل النتائج في الجلسة
if 'history' not in st.session_state:
    st.session_state.history = []

# زر الحساب
if st.button("احسب"):
    if operation == "جمع":
        result = num1 + num2
    elif operation == "طرح":
        result = num1 - num2
    elif operation == "ضرب":
        result = num1 * num2
    elif operation == "قسمة":
        if num2 != 0:
            result = num1 / num2
        else:
            result = None
            st.error("❌ لا يمكن القسمة على صفر")
    if result is not None:
        st.success(f"✅ النتيجة: {result}")
        # إضافة النتيجة لسجل العمليات
        st.session_state.history.append(f"{num1} {operation} {num2} = {result}")

# عرض سجل النتائج
if st.session_state.history:
    st.subheader("سجل النتائج السابقة")
    for item in st.session_state.history:
        st.write(item)

# تعليمات إضافية
st.info("هذا البرنامج يقوم بالعمليات الحسابية الأساسية على الرقمين المدخلين. يمكنك رؤية سجل النتائج أثناء استخدامك للتطبيق.")
