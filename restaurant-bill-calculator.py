import streamlit as st

st.title("🍽️ حاسبة الفاتورة - مطعم الذكاء الاصطناعي")

# 🧾 إدخال بيانات المستخدم
customer_name = st.text_input("👤 أدخل اسمك:")

items_input = st.text_area("🍔 أدخل الأسعار مفصولة بفواصل (مثال: 100,200,300):")
discount = st.number_input("💸 نسبة الخصم (%)", min_value=0.0, value=0.0, step=1.0)
tax = st.number_input("🧾 نسبة الضريبة (%)", min_value=0.0, value=0.0, step=1.0)
delivery = st.number_input("🚚 تكلفة التوصيل", min_value=0.0, value=0.0, step=1.0)

# 🔘 زر الحساب
if st.button("احسب الفاتورة"):
    if not customer_name:
        st.warning("⚠️ من فضلك أدخل اسمك أولاً.")
    elif not items_input:
        st.warning("⚠️ من فضلك أدخل الأسعار.")
    else:
        try:
            # تحويل الأسعار من نص إلى قائمة أرقام
            items = [float(x.strip()) for x in items_input.split(",") if x.strip()]
            basic_total = sum(items)

            # حساب الخصم والضريبة
            discount_value = (discount / 100) * basic_total
            tax_value = (tax / 100) * basic_total

            # المجموع النهائي
            final_total = basic_total - discount_value + tax_value + delivery

            # 🧮 عرض النتائج
            st.success(f"👋 أهلاً بك يا {customer_name}!")
            st.write(f"💰 المجموع الأساسي: {basic_total:.2f} جنيه")
            st.write(f"🏷️ قيمة الخصم: {discount_value:.2f} جنيه")
            st.write(f"🧾 قيمة الضريبة: {tax_value:.2f} جنيه")
            st.write(f"🚚 تكلفة التوصيل: {delivery:.2f} جنيه")
            st.markdown("---")
            st.subheader(f"💵 المجموع النهائي: {final_total:.2f} جنيه")

        except ValueError:
            st.error("⚠️ تأكد أن الأسعار أرقام مفصولة بفواصل فقط.")
