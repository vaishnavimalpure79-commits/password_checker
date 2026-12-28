import streamlit as st
import re

st.set_page_config(page_title="Password Checker", page_icon="🔐")

st.title("🔐 Password Strength Checker")
st.write("Check how strong your password is!")

password = st.text_input("Enter your password:", type="password")

if password:

    score=0

 
    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score +=1
    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1


    st.subheader("Password Analysis")

    st.write("Length:", len(password))

    if score <= 2:
        st.error("Weak Password ❌")

    elif score <= 4:
        st.warning("Medium Password ⚠️")

    else:
        st.success("Strong Password ✅")

    st.write("Your Score:", score, "/ 5")

    st.progress(score / 5)

    st.subheader("Password Requirements")

    st.write("✔ At least 8 characters" if len(password) >= 8 else "❌ At least 8 characters")
    st.write("✔ Uppercase letter" if re.search(r"[A-Z]", password) else "❌ Uppercase letter")
    st.write("✔ Lowercase letter" if re.search(r"[a-z]", password) else "❌ Lowercase letter")
    st.write("✔ Number" if re.search(r"[0-9]", password) else "❌ Number")
    st.write("✔ Special character" if re.search(r"[^A-Za-z0-9]", password) else "❌ Special character")