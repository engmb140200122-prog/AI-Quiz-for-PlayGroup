import streamlit as st
import random
import html

st.set_page_config(
    page_title="AI Quiz for Playgroup",
    page_icon="🎈",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Picture artwork is loaded from Twemoji's public SVG image library.
# An internet connection is required to display these pictures.
def emoji_url(emoji):
    codepoints = "-".join(
        f"{ord(char):x}" for char in emoji
        if char not in ("\ufe0f", "\u200d")
    )
    return f"https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/{codepoints}.svg"


QUESTIONS = [
    {
        "question": "Which one is a CAT?",
        "picture": "🐾",
        "options": [("🐶", "Dog"), ("🐱", "Cat"), ("🐰", "Rabbit"), ("🐮", "Cow")],
        "answer": "Cat",
    },
    {
        "question": "Which picture shows an APPLE?",
        "picture": "🍎",
        "options": [("🍌", "Banana"), ("🍇", "Grapes"), ("🍎", "Apple"), ("🍊", "Orange")],
        "answer": "Apple",
    },
    {
        "question": "Which one can FLY in the sky?",
        "picture": "☁️",
        "options": [("🐟", "Fish"), ("🐦", "Bird"), ("🐢", "Turtle"), ("🐘", "Elephant")],
        "answer": "Bird",
    },
    {
        "question": "Which one is YELLOW?",
        "picture": "🌈",
        "options": [("🍓", "Red strawberry"), ("🍃", "Green leaf"), ("🍋", "Yellow lemon"), ("🫐", "Blue berries")],
        "answer": "Yellow lemon",
    },
    {
        "question": "Which animal says MEOW?",
        "picture": "🐾",
        "options": [("🐱", "Cat"), ("🐶", "Dog"), ("🦆", "Duck"), ("🐑", "Sheep")],
        "answer": "Cat",
    },
    {
        "question": "What do we use to BRUSH our teeth?",
        "picture": "😁",
        "options": [("🪥", "Toothbrush"), ("🥄", "Spoon"), ("🧸", "Teddy bear"), ("👟", "Shoe")],
        "answer": "Toothbrush",
    },
    {
        "question": "Which one is a FRUIT?",
        "picture": "🍉",
        "options": [("🚗", "Car"), ("🍉", "Watermelon"), ("⚽", "Ball"), ("🪑", "Chair")],
        "answer": "Watermelon",
    },
    {
        "question": "How many stars can you see?",
        "picture": "⭐ ⭐ ⭐",
        "options": [("1️⃣", "One"), ("2️⃣", "Two"), ("3️⃣", "Three"), ("4️⃣", "Four")],
        "answer": "Three",
    },
    {
        "question": "Which one lives in WATER?",
        "picture": "🌊",
        "options": [("🐠", "Fish"), ("🐈", "Cat"), ("🐓", "Rooster"), ("🐪", "Camel")],
        "answer": "Fish",
    },
    {
        "question": "Which shape is a CIRCLE?",
        "picture": "🔺",
        "options": [("🟥", "Square"), ("🔺", "Triangle"), ("⚪", "Circle"), ("⭐", "Star")],
        "answer": "Circle",
    },
]


def show_emoji(emoji, size=76):
    url = emoji_url(emoji)
    st.markdown(
        f'<div style="text-align:center">'
        f'<img src="{url}" alt="{html.escape(emoji)}" '
        f'style="width:{size}px;height:{size}px;object-fit:contain;">'
        f'</div>',
        unsafe_allow_html=True,
    )


def start_quiz():
    st.session_state.question_index = 0
    st.session_state.score = 0
    st.session_state.selected_answer = None
    st.session_state.finished = False
    st.session_state.answered = False


if "question_index" not in st.session_state:
    start_quiz()

# Bright, simple styling designed for young children.
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #fff8df 0%, #eef8ff 100%);
    }
    h1, h2, h3, p { color: #263b59; }
    .main-title {
        text-align:center; color:#5635a5; font-size: clamp(30px, 5vw, 44px);
        font-weight:900; margin-bottom:0;
    }
    .subtitle { text-align:center; color:#52627a; font-size:18px; }
    .question-card {
        background:white; border:3px solid #ffd66b; border-radius:22px;
        padding:18px; text-align:center; box-shadow:0 4px 12px #00000010;
        margin:12px 0;
    }
    .question-text { font-size:27px; font-weight:800; color:#263b59; }
    div.stButton > button {
        min-height:58px; border-radius:16px; border:2px solid #b9d9ff;
        background:white; color:#263b59; font-size:18px; font-weight:700;
        width:100%;
    }
    div.stButton > button:hover {
        border-color:#7956d8; color:#5635a5; background:#f4efff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🎈 AI Quiz for Playgroup 🎈</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Learn, look, and have fun!</div>', unsafe_allow_html=True)

if not st.session_state.finished:
    idx = st.session_state.question_index
    q = QUESTIONS[idx]

    st.progress((idx + 1) / len(QUESTIONS), text=f"Question {idx + 1} of {len(QUESTIONS)}")
    st.markdown('<div class="question-card">', unsafe_allow_html=True)
    show_emoji(q["picture"], 105)
    st.markdown(f'<div class="question-text">{html.escape(q["question"])}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # Four large picture choices.
    cols = st.columns(2)
    for option_index, (emoji, label) in enumerate(q["options"]):
        with cols[option_index % 2]:
            with st.container(border=True):
                show_emoji(emoji, 76)
                if not st.session_state.answered:
                    if st.button(label, key=f"q{idx}_option{option_index}", use_container_width=True):
                        st.session_state.selected_answer = label
                        st.session_state.answered = True
                        if label == q["answer"]:
                            st.session_state.score += 1
                        st.rerun()
                else:
                    st.button(
                        label,
                        key=f"locked_q{idx}_option{option_index}",
                        disabled=True,
                        use_container_width=True,
                    )

    if st.session_state.answered:
        if st.session_state.selected_answer == q["answer"]:
            st.success("🌟 Excellent! That is correct!")
        else:
            st.info(f"Good try! The correct answer is **{q['answer']}**.")
        if st.button("Next ➜" if idx < len(QUESTIONS) - 1 else "See My Result 🏆", type="primary", use_container_width=True):
            if idx < len(QUESTIONS) - 1:
                st.session_state.question_index += 1
                st.session_state.selected_answer = None
                st.session_state.answered = False
            else:
                st.session_state.finished = True
            st.rerun()

else:
    score = st.session_state.score
    st.balloons()
    st.markdown("<div class='question-card'>", unsafe_allow_html=True)
    show_emoji("🏆", 120)
    st.markdown("<h2 style='text-align:center'>Quiz Complete!</h2>", unsafe_allow_html=True)
    st.markdown(
        f"<h1 style='text-align:center;color:#5635a5'>{score} / {len(QUESTIONS)}</h1>",
        unsafe_allow_html=True,
    )
    if score == len(QUESTIONS):
        st.markdown("<h3 style='text-align:center'>Amazing! You got every answer right! 🌟</h3>", unsafe_allow_html=True)
    elif score >= 7:
        st.markdown("<h3 style='text-align:center'>Well done! Keep learning! 🎉</h3>", unsafe_allow_html=True)
    else:
        st.markdown("<h3 style='text-align:center'>Good effort! Let's practise again! 💛</h3>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    if st.button("🔄 Play Again", type="primary", use_container_width=True):
        start_quiz()
        st.rerun()

st.markdown("---")
st.caption("AI Quiz for Playgroup • Picture-based learning • 10 questions")
