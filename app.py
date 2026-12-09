
import streamlit as st

st.title("🎮 Моята колекция от игри")

# Масиви с информация за игрите
games = [
    "Fortnite",
    "FIFA",
    "Rocket League",
    "CS 2",
    "GTA VI"
]

genres = [
    "Екшън",
    "Спортна",
    "Спортна",
    "Екшън",
    "Екшън"
]

images = [
    "https://gaming-cdn.com/images/news/articles/18353/cover/1000x563/fortnite-will-soon-be-back-in-the-google-play-store-worldwide-cover69a9741a49da4.jpg",
    "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1506830/capsule_616x353.jpg?t=1712678728",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRRk7Mfvs6nGCe_HIR8kIiZD6yMBHHAEIvVSllNK1N6iA&s=10",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSLnWcDb--Z04hiEumasUqzFcRNvYwqR04BJILOIATLZA&s=10",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRxU0lWi5Nero30cGnkS81LlCw4qIRBEw0cDLzU9u8QOA&s=10"
]

# Извеждане на игрите в две колони
st.header("🎮 Моите любими игри")

col1, col2 = st.columns(2)

for i in range(len(games)):
    if i % 2 == 0:
        with col1:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
    else:
        with col2:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)

    st.divider()
