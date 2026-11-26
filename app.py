import random
import streamlit as st

st.title("🐍 Snake Water Gun 🔫")

choices = ["Snake", "Water", "Gun"]
emojis = ["🐍", "💧", "🔫"]

user_choice = st.radio("Choose your move:", choices, horizontal=True)

if st.button("Play"):
    user_index = choices.index(user_choice)
    computer_index = random.randint(0, 2)

    matrix = [
        ["Draw", "Win", "Lose"],
        ["Lose", "Draw", "Win"],
        ["Win", "Lose", "Draw"]
    ]

    result = matrix[user_index][computer_index]

    st.write(f"**You chose:** {emojis[user_index]} {choices[user_index]}")
    st.write(f"**Computer chose:** {emojis[computer_index]} {choices[computer_index]}")

    if result == "Win":
        st.success("🎉 You Win!")
    elif result == "Lose":
        st.error("💀 You Lose!")
    else:
        st.info("🤝 It's a Draw!")
