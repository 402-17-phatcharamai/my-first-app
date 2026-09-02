import streamlit as st

st.set_page_config(page_title="VAT 7% Calculator", layout="centered")

st.title("คำนวณราคาภาษี VAT 7%")

# ช่องกรอกข้อมูล
price = st.number_input("ราคาสินค้าก่อนคิดราคาภาษี (บาท)", min_value=0.0, step=100.0, format="%.2f")

if st.button("คำนวณภาษี", type="primary"):
    vat = price * 0.07
    total = price + vat
    
    st.success(f"**ภาษี (7%):** {vat:,.2f} บาท")
    st.info(f"**ราคารวมทั้งสิ้น:** {total:,.2f} บาท")
