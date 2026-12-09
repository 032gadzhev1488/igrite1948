


import streamlit as st

st.set_page_config(
    page_title="Моята колекция от игри",
    page_icon="🎮",
    layout="wide"
)

# Дизайн с CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090979, #1b1b3a, #000000);
}

h1 {
    text-align: center;
    color: #00e5ff !important;
    font-size: 45px !important;
    text-shadow: 0 0 15px #00e5ff;
}

h2 {
    color: #ffcc00 !important;
    text-align: center;
}

.game-card {
    background: linear-gradient(145deg, #252550, #11112b);
    padding: 20px;
    border-radius: 20px;
    border: 2px solid #00e5ff;
    box-shadow: 0 0 15px #00e5ff55;
    text-align: center;
    margin-bottom: 15px;
    transition: 0.3s;
}

.game-card:hover {
    transform: scale(1.03);
    box-shadow: 0 0 25px #00e5ff;
}

.game-name {
    color: #ffffff;
    font-size: 25px;
    font-weight: bold;
    margin-bottom: 10px;
}

.genre {
    color: #ffcc00;
    font-size: 18px;
}

.game-image {
    width: 100%;
    height: 220px;
    object-fit: cover;
    border-radius: 15px;
    margin-bottom: 25px;
}

</style>
""", unsafe_allow_html=True)

# Заглавие
st.title("🎮 МОЯТА КОЛЕКЦИЯ ОТ ИГРИ")

st.markdown(
    "<h2>🔥 Моите любими игри 🔥</h2>",
    unsafe_allow_html=True
)

# Игри
games = [
    "Fortnite",
    "FIFA",
    "Rocket League",
    "CS 2",
    "GTA VI",
    "Brawl Stars",
    "Chess"
]

# Жанрове
genres = [
    "Екшън",
    "Спортна",
    "Спортна",
    "Екшън",
    "Екшън",
    "Екшън",
    "Стратегия"
]

# Снимки
images = [
    "https://gaming-cdn.com/images/news/articles/18353/cover/1000x563/fortnite-will-soon-be-back-in-the-google-play-store-worldwide-cover69a9741a49da4.jpg",

    "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1506830/capsule_616x353.jpg?t=1712678728",

    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRRk7Mfvs6nGCe_HIR8kIiZD6yMBHHAEIvVSllNK1N6iA&s=10",

    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSLnWcDb--Z04hiEumasUqzFcRNvYwqR04BJILOIATLZA&s=10",

    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRxU0lWi5Nero30cGnkS81LlCw4qIRBEw0cDLzU9u8QOA&s=10",

    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR0llR8-m3uLBTJWxXEnFnqC-0Yv4K48P2Yo8V9DAUIJg&s=10",

    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTUxeZ88tlVvPym3r8gzTnujK6zwKXy_1PhjyjH9ocKBw&s=10"
]

# Показване на игрите в две колони
col1, col2 = st.columns(2)

for i in range(len(games)):

    col = col1 if i % 2 == 0 else col2

    with col:

        # Карта на играта
        st.markdown(f"""
        <div class="game-card">
            <div class="game-name">
                🎮 {games[i]}
            </div>
            <div class="genre">
                Жанр: {genres[i]}
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Снимка с еднакъв размер
        st.markdown(f"""
        <img src="{images[i]}" class="game-image">
        """, unsafe_allow_html=True)

# Долен текст
st.markdown("""
<hr>

<h3 style="
    text-align:center;
    color:#00e5ff;
">
🏆 Геймърската ми колекция 🏆
</h3>

<p style="
    text-align:center;
    color:white;
    font-size:18px;
">
Благодаря, че разгледа моята колекция! 🎮
</p>
""", unsafe_allow_html=True)
