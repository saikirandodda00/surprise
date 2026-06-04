
import streamlit as st
import time

st.set_page_config(
    page_title="💜 For Srushti 💜",
    page_icon="💜",
    layout="centered"
)

if "revealed" not in st.session_state:
    st.session_state.revealed = False

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,800;1,600&family=DM+Sans:wght@300;400;500;600&display=swap');

#MainMenu, footer, header { visibility: hidden; }
*, *::before, *::after { box-sizing: border-box; }

.stApp {
    background: linear-gradient(160deg, #fdf6ff 0%, #f5eeff 50%, #fef0f8 100%);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 780px !important;
    padding: 2rem 1.5rem 5rem;
}

/* ── Floating petals ── */
.petal-bg {
    position: fixed; top:0; left:0;
    width:100vw; height:100vh;
    pointer-events:none; z-index:0; overflow:hidden;
}
.petal { position:absolute; font-size:20px; opacity:0.15; animation:drift linear infinite; }
.petal:nth-child(1) { left:4%;  animation-duration:15s; animation-delay:0s;  top:-40px; }
.petal:nth-child(2) { left:16%; animation-duration:19s; animation-delay:4s;  top:-40px; }
.petal:nth-child(3) { left:30%; animation-duration:13s; animation-delay:7s;  top:-40px; }
.petal:nth-child(4) { left:48%; animation-duration:17s; animation-delay:2s;  top:-40px; }
.petal:nth-child(5) { left:62%; animation-duration:21s; animation-delay:5s;  top:-40px; }
.petal:nth-child(6) { left:76%; animation-duration:14s; animation-delay:8s;  top:-40px; }
.petal:nth-child(7) { left:89%; animation-duration:18s; animation-delay:1s;  top:-40px; }
.petal:nth-child(8) { left:95%; animation-duration:16s; animation-delay:10s; top:-40px; }
@keyframes drift {
    0%   { transform:translateY(-60px) rotate(0deg);   opacity:0;    }
    10%  { opacity:0.18; }
    90%  { opacity:0.18; }
    100% { transform:translateY(110vh) rotate(360deg); opacity:0; }
}

/* ── Hero card ── */
.hero-card {
    background: linear-gradient(145deg,#fff0fb,#ede9ff,#e8f3ff);
    border-radius: 32px;
    padding: 50px 44px 42px;
    text-align: center;
    box-shadow: 0 20px 60px rgba(160,100,200,0.14), inset 0 1px 0 rgba(255,255,255,0.9);
    border: 1px solid rgba(200,160,240,0.25);
    position: relative; overflow: hidden;
}
.hero-card::before {
    content:''; position:absolute; top:-60px; right:-60px;
    width:200px; height:200px;
    background:radial-gradient(circle,rgba(200,130,255,0.15),transparent 70%);
    border-radius:50%;
}
.hero-title {
    font-family:'Playfair Display',serif;
    font-size:clamp(2rem,5vw,2.8rem);
    font-weight:800;
    background:linear-gradient(135deg,#7c2fbd,#c040b8,#5a1f90);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;
    margin:12px 0 20px; line-height:1.2;
}
.hero-sub {
    font-size:1.05rem; line-height:1.9; color:#4a3560;
    max-width:560px; margin:0 auto; font-weight:400;
}
.emoji-row { font-size:26px; letter-spacing:8px; margin-bottom:8px; display:block; }

/* ── Divider ── */
.fancy-divider {
    text-align:center; font-size:18px; color:#b06ed4;
    letter-spacing:8px; margin:1.8rem 0; opacity:0.55;
}

/* ── Section label ── */
.section-label {
    font-family:'Playfair Display',serif; font-size:1.3rem;
    font-style:italic; color:#7c3aed; text-align:center; margin:1.5rem 0 0.5rem;
}

/* ── Quiz card ── */
.quiz-card {
    background:#ffffff; border-radius:24px; padding:32px 36px;
    box-shadow:0 8px 40px rgba(140,80,200,0.10);
    border:1px solid rgba(180,130,255,0.18); margin-top:1rem;
}
.quiz-q {
    font-size:1.1rem; color:#3d2555; font-weight:600;
    text-align:center; margin-bottom:1.2rem;
}

/* ── Radio ── */
div[data-testid="stRadio"] label {
    background:linear-gradient(135deg,#fdf4ff,#f3eeff);
    border:1.5px solid rgba(160,100,240,0.25);
    border-radius:14px; padding:14px 20px !important;
    margin:6px 0 !important; cursor:pointer;
    font-size:1rem; color:#3d2555; font-weight:500;
    transition:all 0.2s ease; display:flex !important; align-items:center;
}
div[data-testid="stRadio"] label:hover {
    background:linear-gradient(135deg,#f0e0ff,#e6d8ff);
    border-color:rgba(140,60,210,0.5); transform:translateX(5px);
    box-shadow:0 4px 18px rgba(140,60,210,0.13);
}
div[data-testid="stRadio"] [data-testid="stMarkdownContainer"] p {
    font-size:1rem !important; margin:0 !important; color:#3d2555 !important;
}

/* ── Button ── */
.stButton > button {
    background:linear-gradient(135deg,#8b2fc9,#c040b8) !important;
    color:white !important; border:none !important; border-radius:999px !important;
    padding:0.78rem 2rem !important; font-family:'DM Sans',sans-serif !important;
    font-size:1.05rem !important; font-weight:700 !important; letter-spacing:0.5px !important;
    cursor:pointer !important; transition:all 0.25s ease !important;
    box-shadow:0 6px 24px rgba(140,40,200,0.32) !important; margin-top:1rem !important;
}
.stButton > button:hover {
    transform:translateY(-2px) !important;
    box-shadow:0 10px 32px rgba(140,40,200,0.45) !important;
    background:linear-gradient(135deg,#7a20b8,#b030a8) !important;
}

/* ══════════════════════════════════════
   PHOTO — big, centered, no Streamlit wrapper issues
   ══════════════════════════════════════ */
.photo-section {
    text-align: center;
    margin: 2rem 0 1.5rem;
}
.photo-section img {
    width: 300px !important;
    height: 300px !important;
    border-radius: 50% !important;
    object-fit: cover !important;
    border: 5px solid #fff !important;
    box-shadow:
        0 0 0 7px rgba(160,80,240,0.28),
        0 0 0 14px rgba(200,100,255,0.12),
        0 20px 60px rgba(130,40,200,0.30) !important;
    display: inline-block !important;
}
.photo-fallback {
    width:300px; height:300px; border-radius:50%;
    background:linear-gradient(135deg,#e9d5ff,#ddd6fe,#f5d0fe);
    display:inline-flex; align-items:center; justify-content:center;
    font-size:90px;
    border:5px solid #fff;
    box-shadow: 0 0 0 7px rgba(160,80,240,0.28), 0 0 0 14px rgba(200,100,255,0.12), 0 20px 60px rgba(130,40,200,0.30);
}
.photo-caption {
    font-family:'Playfair Display',serif;
    font-style:italic; font-size:1.05rem;
    color:#7c3aed; margin-top:14px; letter-spacing:0.5px;
}

/* ══════════════════════════════════════
   REVEAL CARD — WHITE background, dark text
   ══════════════════════════════════════ */
.reveal-card {
    background: #ffffff;
    border-radius: 32px;
    padding: 44px 44px 40px;
    margin-top: 1.5rem;
    box-shadow:
        0 4px 0 #f0e0ff,
        0 20px 60px rgba(140,60,200,0.13);
    border: 2px solid rgba(180,100,255,0.20);
    position: relative;
    overflow: hidden;
}
.reveal-card::before {
    content:''; position:absolute; top:-50px; right:-50px;
    width:220px; height:220px;
    background:radial-gradient(circle,rgba(200,140,255,0.18),transparent 65%);
    border-radius:50%; pointer-events:none;
}
.reveal-card::after {
    content:''; position:absolute; bottom:-60px; left:-50px;
    width:200px; height:200px;
    background:radial-gradient(circle,rgba(160,100,255,0.10),transparent 65%);
    border-radius:50%; pointer-events:none;
}

/* Badge at top of reveal */
.badge-pill {
    display:inline-block;
    background:linear-gradient(135deg,#9b30d0,#c040b8);
    color:#ffffff; padding:10px 26px; border-radius:999px;
    font-weight:800; font-size:0.85rem; letter-spacing:1.5px;
    text-transform:uppercase; box-shadow:0 6px 20px rgba(150,40,200,0.35);
    margin-bottom:1.4rem;
}

/* Heading inside reveal */
.reveal-heading {
    font-family:'Playfair Display',serif;
    font-size:clamp(1.6rem,4vw,2.2rem); font-weight:800;
    color:#3a1060; margin:0 0 1.4rem; line-height:1.25;
    text-align:center;
}

/* ── Trait pills — ON WHITE background ── */
.traits-grid {
    display:flex; flex-wrap:wrap; gap:10px;
    justify-content:center; margin:0 0 1.6rem;
}
.trait-pill {
    display:inline-flex; align-items:center; gap:7px;
    background:linear-gradient(135deg,#f3e8ff,#ede0ff);
    border:1.5px solid rgba(140,60,210,0.30);
    color:#4a1580;
    padding:11px 20px; border-radius:999px;
    font-size:0.97rem; font-weight:700; letter-spacing:0.2px;
    transition:transform 0.2s ease, box-shadow 0.2s ease;
}
.trait-pill:hover {
    transform:scale(1.06);
    box-shadow:0 4px 16px rgba(140,60,210,0.20);
    background:linear-gradient(135deg,#ead9ff,#ddd0f8);
}

/* ── Letter box — ON WHITE background ── */
.letter-box {
    background:linear-gradient(145deg,#fdf5ff,#f8f0ff);
    border:1.5px solid rgba(160,90,240,0.20);
    border-left: 4px solid #a855f7;
    border-radius:20px; padding:30px 32px;
    margin-top:0.4rem; line-height:2;
    font-size:1rem; color:#2d1045; font-weight:400;
    position:relative; z-index:1;
}
.letter-greeting {
    font-family:'Playfair Display',serif;
    font-size:1.3rem; color:#6b21a8;
    font-weight:700; display:block; margin-bottom:16px;
}
.letter-highlight {
    color:#7c22b8; font-weight:700;
}
.letter-lines { color:#6b21a8; font-weight:600; display:block; margin:4px 0; }

/* ── Wishes card ── */
.wishes-card {
    background:linear-gradient(145deg,#fdf5ff,#f8f0ff,#fef3fb);
    border-radius:28px; padding:36px 36px;
    margin-top:1.5rem;
    border:1.5px solid rgba(180,100,255,0.22);
    box-shadow:0 12px 40px rgba(160,60,220,0.10);
}
.wishes-card h3 {
    font-family:'Playfair Display',serif;
    font-size:1.5rem; font-weight:700; color:#6b21a8;
    text-align:center; margin-bottom:1.2rem;
}
.wish-item {
    display:flex; align-items:flex-start; gap:14px;
    background:#ffffff; border-radius:14px;
    padding:15px 18px; margin-bottom:10px;
    box-shadow:0 2px 12px rgba(160,60,220,0.07);
    border-left:3px solid #a855f7;
}
.wish-icon { font-size:22px; flex-shrink:0; margin-top:2px; }
.wish-text { font-size:1rem; color:#2d1045; line-height:1.7; font-weight:400; }

/* ── Footer ── */
.footer-text {
    text-align:center; color:#7c3aed;
    font-size:1.05rem; margin-top:2rem; padding:1.2rem;
}

@media (max-width:640px) {
    .hero-card { padding:36px 22px 30px; }
    .reveal-card { padding:30px 20px; }
    .quiz-card { padding:24px 18px; }
    .wishes-card { padding:24px 18px; }
    .letter-box { padding:22px 18px; }
    .photo-section img, .photo-fallback { width:240px !important; height:240px !important; }
}
</style>

<div class="petal-bg">
  <span class="petal">🌸</span>
  <span class="petal">✨</span>
  <span class="petal">💜</span>
  <span class="petal">🌷</span>
  <span class="petal">⭐</span>
  <span class="petal">🌸</span>
  <span class="petal">💫</span>
  <span class="petal">🌷</span>
</div>
""", unsafe_allow_html=True)

# ── HERO ──────────────────────────────────────────
st.markdown("""
<div class="hero-card">
    <span class="emoji-row">💜 ✨ 🌸 ✨ 💜</span>
    <h1 class="hero-title">Things We Love About Srushti</h1>
    <p class="hero-sub">
        Some people light up a room without realising it.<br>
        Some people leave a mark on every heart they touch.<br><br>
        This tiny corner of the internet is dedicated to one of those people —
        <strong>You</strong> 🌸 — and the beautiful impact you leaves behind.<br><br>
        <em>But first… a very important (and totally scientific) question. 😌</em>
    </p>
</div>

""", unsafe_allow_html=True)

st.markdown('<div class="fancy-divider">· · · ✦ · · ·</div>', unsafe_allow_html=True)

# ── QUIZ ──────────────────────────────────────────
st.markdown('<p class="section-label">✨ The Big Question ✨</p>', unsafe_allow_html=True)

st.markdown("""
<div class="quiz-card">
<p class="quiz-q">What's the <em>first</em> thing that comes to mind when you think of You?</p>
</div>
""", unsafe_allow_html=True)

answer = st.radio(
    "",
    options=[
        "🌷  your warmth that makes everyone feel at home",
        "😊  That smile — it really should have its own fan club",
        "✨  The quiet magic you brings to every room",
        "💜  Honestly? All of the above, and then some",
    ],
    index=None,
    label_visibility="collapsed"
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    reveal_btn = st.button("💜 Reveal The Secret 💜", use_container_width=True)

if reveal_btn:
    if answer is None:
        st.warning("🌸 Pick one! (We know it's hard — all options are true.)")
    else:
        st.balloons()
        st.session_state.revealed = True

# ── REVEAL ────────────────────────────────────────
if st.session_state.revealed:

    st.markdown('<div class="fancy-divider">· · · ✦ · · ·</div>', unsafe_allow_html=True)

    # ── BIG CENTERED PHOTO ──
    try:
        # Use columns trick to center the Streamlit image widget
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            st.image("srushti.jpg", use_container_width=True,
                     caption="🌷 Too Cute to Handle, Too Srushti to Explain 🌷")
            st.markdown("""
            <style>
            /* Make the image circular */
            [data-testid="stImage"] img {
                border-radius: 50% !important;
                border: 5px solid #fff !important;
                box-shadow:
                    0 0 0 7px rgba(160,80,240,0.28),
                    0 0 0 14px rgba(200,100,255,0.12),
                    0 20px 60px rgba(130,40,200,0.30) !important;
                aspect-ratio: 1/1 !important;
                object-fit: cover !important;
            }
            [data-testid="stImage"] figcaption {
                color: #7c3aed !important;
                font-style: italic !important;
                font-size: 1rem !important;
                text-align: center !important;
                margin-top: 10px !important;
            }
            </style>
            """, unsafe_allow_html=True)
    except:
        st.markdown("""
        <div class="photo-section">
            <div class="photo-fallback">🌸</div>
                     caption="🌷 Too Cute to Handle, Too Srushti to Explain 🌷)
            <p class="photo-caption"></p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <p style="text-align:center; font-size:1.1rem; color:#9333ea;
              letter-spacing:10px; margin:1rem 0 1.5rem;">
        ✨ 🌸 💜 🌸 ✨
    </p>
    """, unsafe_allow_html=True)

    # ── REVEAL CARD (WHITE) ──
    st.markdown('<div class="reveal-card">', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; position:relative; z-index:1;">
        <span class="badge-pill">✨ THINGS WE LOVE ABOUT SRUSHTI ✨</span>
        <h2 class="reveal-heading">
            It&rsquo;s not just one thing.<br>It&rsquo;s everything.
        </h2>
    </div>
    """, unsafe_allow_html=True)

    traits = [
        ("💖", "Kind Heart"),
        ("☀️", "Positive Energy"),
        ("🌸", "Beautiful Soul"),
        ("✨", "Thoughtful"),
        ("😊", "Unforgettable Smile"),
        ("💜", "One Of A Kind"),
        ("🌟", "Genuine"),
        ("🌷", "Warm Presence"),
    ]
    pills = "".join(
        f'<span class="trait-pill">{icon} {label}</span>' for icon, label in traits
    )
    st.markdown(
        f'<div class="traits-grid" style="position:relative;z-index:1;">{pills}</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="letter-box">
        <span class="letter-greeting">Dear Srushti,</span>
        <p style="margin:0 0 16px;">
            This was never really a quiz. 💜
        </p>
        <p style="margin:0 0 16px;">
            The answer was always going to be the same — because
            <span class="letter-highlight">every single option described you</span>,
            and even all of them together still don&rsquo;t quite capture it.
        </p>
        <p style="margin:0 0 16px;">
            You&rsquo;re the kind of person who makes people feel
            <span class="letter-highlight">comfortable, seen, and valued</span> —
            not because you&rsquo;re trying to, but simply because that&rsquo;s who you are.
        </p>
        <p style="margin:0 0 16px;">
            Your kindness isn&rsquo;t loud. It&rsquo;s in the little things —
            the way you show up, the way you listen,
            the way you make ordinary moments feel a little more special.
        </p>
        <span class="letter-lines">Some people are remembered because they&rsquo;re loud.</span>
        <span class="letter-lines">Some because they&rsquo;re extraordinary.</span>
        <span class="letter-lines" style="margin-bottom:16px;">And some because they&rsquo;re genuinely, deeply good.</span>
        <p style="margin:16px 0 0; font-size:1.05rem;">
            You&rsquo;re in that last group.<br>
            And that&rsquo;s the rarest thing of all. 🌸
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)  # close reveal-card

    # ── WISHES ──
    st.markdown('<div class="wishes-card">', unsafe_allow_html=True)
    st.markdown("<h3>💼 Best Wishes For Your New Journey</h3>", unsafe_allow_html=True)

    wishes = [
        ("✨", "May every new chapter bring exciting opportunities worth smiling about."),
        ("🌸", "May you meet wonderful people who see all the magic you carry."),
        ("💜", "May your hard work always be recognised and beautifully rewarded."),
        ("🌈", "May happiness find you around every corner, expected or not."),
        ("⭐", "May you never, ever stop being the amazing person you already are."),
    ]
    for icon, text in wishes:
        st.markdown(f"""
        <div class="wish-item">
            <span class="wish-icon">{icon}</span>
            <span class="wish-text">{text}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <p style="text-align:center; margin-top:1.6rem; color:#6b21a8;
              font-size:1.05rem; line-height:2.1; font-weight:500;">
        Keep smiling. Keep shining.<br>
        Keep being <strong>wonderfully,you.</strong> 💜✨
    </p>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="footer-text">
        🌷 With lots of love and good wishes 🌷<br>
        <span style="font-size:24px; letter-spacing:7px; display:inline-block; margin-top:8px;">
            💜 ✨ 💜 ✨ 💜
        </span>
    </div>
    """, unsafe_allow_html=True)
