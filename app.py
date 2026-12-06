
from flask import Flask, render_template_string

app = Flask(__name__)

NAME = "Влад Білоус"
CLASS = "11-І"

HTML = """
<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Моє учнівське портфоліо</title>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    font-family: 'Inter', sans-serif;
    background: #0b0b12;
    color: white;
}

nav {
    position: sticky;
    top: 0;
    z-index: 10;
    background: rgba(11,11,18,0.92);
    backdrop-filter: blur(15px);
    padding: 20px 8%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #252535;
}

.logo {
    font-size: 22px;
    font-weight: 800;
    color: #a78bfa;
}

nav a {
    color: #c5c5d1;
    text-decoration: none;
    margin-left: 20px;
    font-size: 13px;
}

nav a:hover {
    color: #a78bfa;
}

section {
    padding: 90px 10%;
    scroll-margin-top: 65px;
}

.hero {
    min-height: 580px;
    display: flex;
    align-items: center;
    background:
    radial-gradient(ellipse at 80% 30%, #38206b 0%, transparent 45%);
}

.tag {
    color: #a78bfa;
    font-weight: 700;
    letter-spacing: 2px;
    font-size: 13px;
}

h1 {
    font-size: clamp(40px, 7vw, 75px);
    line-height: 1.1;
    margin: 25px 0;
}

h1 span {
    color: #a78bfa;
}

.hero p {
    color: #aaaaba;
    max-width: 550px;
    line-height: 1.8;
    font-size: 17px;
}

.btn {
    display: inline-block;
    margin-top: 30px;
    padding: 15px 27px;
    border-radius: 10px;
    background: #8b5cf6;
    color: white;
    text-decoration: none;
    font-weight: 700;
}

.btn:hover {
    background: #7043d8;
}

.section-title {
    font-size: 35px;
    margin-bottom: 15px;
}

.subtitle {
    color: #9999aa;
    margin-bottom: 40px;
    line-height: 1.7;
}

.grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 22px;
}

.card {
    background: #151520;
    border: 1px solid #29293b;
    padding: 30px;
    border-radius: 17px;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-6px);
    border-color: #8b5cf6;
}

.card h3 {
    margin: 15px 0;
    font-size: 21px;
}

.card p {
    color: #aaaaba;
    line-height: 1.7;
}

.icon {
    font-size: 35px;
}

.about {
    background: #101019;
}

.company {
    background:
    linear-gradient(120deg, #20143c, #11111c);
    border-radius: 20px;
    padding: 50px;
    border: 1px solid #45316d;
}

.company h3 {
    font-size: 30px;
    color: #c4b5fd;
    margin-bottom: 20px;
}

.company p {
    color: #d0cadd;
    line-height: 1.8;
    max-width: 700px;
}

.poster {
    background: linear-gradient(135deg, #31205b, #9b4de0);
    text-align: center;
    border-radius: 20px;
    padding: 70px 25px;
}

.poster h3 {
    font-size: 38px;
    margin: 20px 0;
}

.poster p {
    line-height: 1.8;
}

.ad {
    background: #171725;
    border-radius: 20px;
    padding: 45px;
    display: flex;
    align-items: center;
    gap: 35px;
}

.ad img {
    width: 40%;
    border-radius: 15px;
    object-fit: cover;
}

.ad-content {
    flex: 1;
}

.gallery {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
}

.gallery img {
    width: 100%;
    height: 210px;
    object-fit: cover;
    border-radius: 13px;
    transition: 0.3s;
}

.gallery img:hover {
    transform: scale(1.03);
}

.skills {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
}

.skill {
    background: #29213e;
    border: 1px solid #594080;
    padding: 13px 20px;
    border-radius: 30px;
    color: #d7c5ff;
}

footer {
    padding: 35px;
    text-align: center;
    background: #101019;
    color: #888899;
    border-top: 1px solid #29293b;
}

@media(max-width: 750px) {
    nav {
        flex-direction: column;
        gap: 15px;
    }

    nav a {
        margin: 0 5px;
        font-size: 11px;
    }

    section {
        padding: 65px 6%;
    }

    .grid, .gallery {
        grid-template-columns: 1fr;
    }

    .ad {
        flex-direction: column;
    }

    .ad img {
        width: 100%;
    }

    .company {
        padding: 30px;
    }
}
</style>
</head>

<body>

<nav>
    <div class="logo">MY PORTFOLIO.</div>
    <div>
        <a href="#about">Про мене</a>
        <a href="#works">Роботи</a>
        <a href="#gallery">Фото</a>
        <a href="#skills">Навички</a>
    </div>
</nav>

<!-- ГОЛОВНА -->

<section class="hero">
    <div>
        <div class="tag">МОЄ УЧНІВСЬКЕ ПОРТФОЛІО</div>

        <h1>Привіт! Я<br><span>{{ name }}</span></h1>

        <p>
            Ласкаво прошу до мого особистого портфоліо!
            Тут зібрані мої творчі роботи, інтереси,
            ідеї та досягнення у сфері графічного дизайну.
        </p>

        <a href="#about" class="btn">Дізнатися більше →</a>
    </div>
</section>

<!-- ПРО МЕНЕ -->

<section class="about" id="about">
    <div class="tag">01 / ПРО МЕНЕ</div>
    <h2 class="section-title">Трохи про себе</h2>
    <p class="subtitle">
        Кожна людина має власні інтереси та захоплення.
        Ось декілька фактів про мене.
    </p>

    <div class="grid">
        <div class="card">
            <div class="icon">👨‍🎓</div>
            <h3>Особиста інформація</h3>
            <p>
                Ім'я: {{ name }}<br>
                Клас: {{ school_class }}<br>
                Мета: розвиватися, здобувати нові знання
                та вдосконалювати свої навички.
            </p>
        </div>

        <div class="card">
            <div class="icon">💻</div>
            <h3>Мої захоплення</h3>
            <p>
                Мене цікавлять комп'ютери, сучасні технології,
                програмування на Python, створення сайтів,
                мотоцикли та цифровий дизайн.
                Люблю дізнаватися щось нове.
            </p>
        </div>
    </div>
</section>

<!-- КОМПАНІЯ -->

<section id="works">
    <div class="tag">02 / ТВОРЧІСТЬ</div>
    <h2 class="section-title">Моя компанія</h2>
    <p class="subtitle">
        Приклад власної вигаданої компанії.
    </p>

    <div class="company">
        <h3>NEXORA DIGITAL</h3>
        <p>
            NEXORA DIGITAL — це вигадана сучасна IT-компанія,
            яка займається створенням вебсайтів,
            розробкою цифрового дизайну та автоматизацією
            різноманітних процесів.
            <br><br>
            Наша мета — поєднувати креативність,
            технології та зручність, щоб створювати
            корисні цифрові продукти для людей.
        </p>
    </div>
</section>

<!-- ДОВІЛЬНА ТЕМА -->

<section>
    <div class="tag">03 / МОЯ РОБОТА</div>
    <h2 class="section-title">Світ майбутнього</h2>
    <p class="subtitle">
        Творча робота на тему розвитку технологій.
    </p>

    <div class="card">
        <img
        src="https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200"
        style="width:100%; border-radius:13px; margin-bottom:20px;"
        alt="Сучасні технології">

        <h3>Технології змінюють світ</h3>
        <p>
            Сучасні технології стали невід'ємною частиною
            нашого життя. Штучний інтелект, робототехніка,
            програмування та автоматизація відкривають
            нові можливості для навчання, роботи
            та спілкування.
        </p>
    </div>
</section>

<!-- СВЯТО -->

<section>
    <div class="tag">04 / СВЯТКОВИЙ ДИЗАЙН</div>
    <h2 class="section-title">Святковий постер</h2>
    <p class="subtitle">
        Власний дизайн привітання з Новим роком.
    </p>

    <div class="poster">
        <div style="font-size:55px;">🎄 ✨ 🎁</div>
        <h3>З НОВИМ РОКОМ!</h3>
        <p>
            Нехай новий рік принесе багато радості,
            щасливих моментів, нових можливостей,
            здійснення мрій та яскравих вражень!
        </p>
    </div>
</section>

<!-- РЕКЛАМА -->

<section>
    <div class="tag">05 / РЕКЛАМА</div>
    <h2 class="section-title">Реклама товару</h2>
    <p class="subtitle">
        Рекламна кампанія для вигаданого товару.
    </p>

    <div class="ad">
        <img
        src="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=900"
        alt="Навушники">

        <div class="ad-content">
            <div class="tag">TECH SOUND X</div>
            <h2 style="font-size:30px; margin:15px 0;">
                Музика без меж
            </h2>
            <p style="color:#aaaaba; line-height:1.8;">
                Сучасні бездротові навушники
                для навчання, відпочинку та подорожей.
                Стильний дизайн і комфорт щодня!
            </p>
            <a href="#gallery" class="btn">
                Дізнатися більше
            </a>
        </div>
    </div>
</section>

<!-- ФОТОКОЛАЖ -->

<section id="gallery" class="about">
    <div class="tag">06 / ГАЛЕРЕЯ</div>
    <h2 class="section-title">Світ навколо нас</h2>
    <p class="subtitle">
        Фотоколаж на тему технологій, творчості
        та сучасного життя.
    </p>

    <div class="gallery">
        <img src="https://images.unsplash.com/photo-1519389950473-47ba0277781c?w=600" alt="Робота за комп'ютером">
        <img src="https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=600" alt="Програмування">
        <img src="https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=600" alt="Навчання">
        <img src="https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=600" alt="Командна робота">
        <img src="https://images.unsplash.com/photo-1519389950473-47ba0277781c?w=600" alt="Технології">
        <img src="https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=600" alt="Робочий простір">
    </div>
</section>

<!-- НАВИЧКИ -->

<section id="skills">
    <div class="tag">07 / МОЇ ЗНАННЯ</div>
    <h2 class="section-title">Чого я навчився?</h2>
    <p class="subtitle">
        Під час вивчення графічного дизайну
        я здобув нові знання та навички.
    </p>

    <div class="grid">
        <div class="card">
            <div class="icon">🎨</div>
            <h3>Основи дизайну</h3>
            <p>
                Навчився поєднувати кольори,
                підбирати шрифти та створювати
                гармонійні композиції.
            </p>
        </div>

        <div class="card">
            <div class="icon">🖼️</div>
            <h3>Робота із зображеннями</h3>
            <p>
                Навчився працювати з фотографіями,
                створювати колажі та рекламні матеріали.
            </p>
        </div>

        <div class="card">
            <div class="icon">💡</div>
            <h3>Креативність</h3>
            <p>
                Навчився генерувати ідеї,
                розробляти власні концепції
                та втілювати їх у дизайні.
            </p>
        </div>

        <div class="card">
            <div class="icon">🌐</div>
            <h3>Цифрові технології</h3>
            <p>
                Ознайомився зі створенням
                цифрового контенту та вебдизайном.
            </p>
        </div>
    </div>

    <h3 style="margin:35px 0 20px;">Мої навички</h3>

    <div class="skills">
        <span class="skill">Графічний дизайн</span>
        <span class="skill">Робота з фото</span>
        <span class="skill">Композиція</span>
        <span class="skill">Підбір кольорів</span>
        <span class="skill">Креативність</span>
        <span class="skill">Вебдизайн</span>
        <span class="skill">Python</span>
    </div>
</section>

<footer>
    <p>© 2026 Моє учнівське портфоліо</p>
    <p style="margin-top:10px;">
        Створено з творчістю та натхненням 💜
    </p>
</footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        name=NAME,
        school_class=CLASS
    )


if __name__ == "__main__":
    app.run(debug=True)
