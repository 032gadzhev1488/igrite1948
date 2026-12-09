import streamlit as st

st.title("🎮 Моята колекция от игри")

st.header("Fortnite")
st.image("https://gaming-cdn.com/images/news/articles/18353/cover/1000x563/fortnite-will-soon-be-back-in-the-google-play-store-worldwide-cover69a9741a49da4.jpg",
         width=300)



За масиви от информация:

# Масиви с информация за игрите
games = [
    "Fortnite",
    "FIFA",
    "Rocket league",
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


Извеждане на информацията чрез цикъл for:
for i in range(len(games)):
    st.subheader(games[i])
    st.write("Жанр:", genres[i])
    st.image(images[i], width=250)
    st.divider()

Обяснение на всеки ред
1. for i in range(len(games)): 

Това е цикъл for, който повтаря определени команди.
- games – името на масива, в който се съхраняват игрите.
- len(games) – функцията len() преброява елементите в масива. В нашия случай те са 5.
- range(5) – създава поредица от числа: 0, 1, 2, 3, 4.
- i – променлива, която приема последователно тези стойности.
Следователно цикълът ще се изпълни 5 пъти.

2. st.subheader(games[i])

Извежда името на играта като подзаглавие.
- st.subheader() – команда на Streamlit за извеждане на подзаглавие.
- games[i] – взема елемента от масива games, който се намира на позиция i.
Например:
- При i = 0 ще се изведе Fortnite.
- При i = 1 ще се изведе FIFA.
- При i = 2 ще се изведе Minecraft Dungeons.
3. st.write("Жанр:", genres[i])

Извежда жанра на съответната игра.
- st.write() – команда за извеждане на текст и информация.
- "Жанр:" – текст, който ще се покаже.
- genres[i] – взема жанра от масива genres на същата позиция i.
Например, ако i = 0, ще се изведе:

Жанр: Приключенска

4. st.image(images[i], width=250)

Показва картинката на съответната игра.
- st.image() – команда на Streamlit за показване на изображение.
- images[i] – взема пътя до картинката от масива images.
- width=250 – задава ширина на изображението от 250 пиксела.
Например, когато i = 0, програмата ще потърси:

images/minecraft.jpg

5. st.divider()

Добавя хоризонтална разделителна линия.

Тя служи за визуално разделяне на информацията за отделните игри, за да изглежда приложението по-подредено.

Ако искаш приложението да изглежда по-красиво:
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


- st.columns(2) създава две колони на страницата.
- col1 е името на първата колона.
- col2 е името на втората колона.
- Знакът = присвоява създадените колони на двете променливи.
Така разделяме страницата на две вертикални части.

- for започва цикъл.
- i е променлива, която приема стойности от 0 до 4.
- len(games) преброява колко игри има в масива.
- range() създава поредица от индекси.
Цикълът ще се изпълни 5 пъти.
