import streamlit as st
from pathlib import Path

# ------------------------------------------------------------
# DIBYA JOSHI - PERSONAL PORTFOLIO WEBSITE
# Run: pip install streamlit
#      streamlit run portfolio.py
# ------------------------------------------------------------

st.set_page_config(
    page_title="Dibya Joshi | Personal Portfolio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- EDIT THESE DETAILS ----------
NAME = "Dibya Joshi"
TAGLINE = "Creative Graphic Designer | Data Entry Specialist | Beginner Web Developer"
LOCATION = "Nepal"
EMAIL = "your-email@example.com"       # Replace with your email
FIVERR_URL = "https://www.fiverr.com/" # Replace with your Fiverr profile link
PHONE = "Add your phone number"        # Optional: replace or leave as it is

# Add a photo at: assets/profile.jpg
PROFILE_PHOTO = Path("assets/profile.jpg")

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: #f6f7fb;
    color: #172033;
}
.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}
.hero {
    background: linear-gradient(120deg, #111827 0%, #243b65 55%, #5266a8 100%);
    border-radius: 28px;
    padding: 3.2rem 3rem;
    color: white;
    margin-bottom: 2rem;
}
.hero h1 {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(2.3rem, 5vw, 4rem);
    font-weight: 800;
    line-height: 1.08;
    margin-bottom: .7rem;
}
.hero p {
    color: #e2e8f0;
    font-size: 1.08rem;
    line-height: 1.7;
}
.eyebrow {
    color: #a5b4fc;
    text-transform: uppercase;
    letter-spacing: .16em;
    font-size: .78rem;
    font-weight: 700;
}
.section-kicker {
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: .14em;
    font-size: .76rem;
    font-weight: 700;
    margin-bottom: .35rem;
}
.section-title {
    font-family: 'Manrope', sans-serif;
    color: #172033;
    font-size: 2rem;
    font-weight: 800;
    margin-top: 0;
}
.panel {
    background: white;
    border: 1px solid #e8ebf2;
    border-radius: 20px;
    padding: 1.35rem 1.45rem;
    height: 100%;
    box-shadow: 0 8px 28px rgba(20, 30, 55, .045);
}
.panel h3 {
    font-family: 'Manrope', sans-serif;
    color: #172033;
    margin-top: .2rem;
}
.muted { color: #64748b; line-height: 1.7; }
.tag {
    display: inline-block;
    padding: .35rem .7rem;
    margin: .2rem .25rem .2rem 0;
    border-radius: 999px;
    background: #eef2ff;
    color: #3b4c91;
    font-size: .8rem;
    font-weight: 600;
}
.project-label {
    color: #5365a5;
    font-size: .75rem;
    font-weight: 700;
    letter-spacing: .1em;
    text-transform: uppercase;
}
.footer {
    text-align: center;
    color: #8490a5;
    padding: 2rem 0 .5rem;
    font-size: .85rem;
}
div[data-testid="stSidebar"] {
    background: #111827;
}
div[data-testid="stSidebar"] * {
    color: #f8fafc;
}
.stButton button, .stLinkButton a {
    border-radius: 12px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## ✨ Portfolio")
    st.caption("Dibya Joshi")
    page = st.radio(
        "Navigate",
        ["Home", "About Me", "Skills & Services", "Portfolio Projects", "Contact"],
        key="portfolio_page",
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption("You can edit your details in the code at the top.")

# ---------- HELPERS ----------
def heading(kicker, title, description=None):
    st.markdown(f'<div class="section-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if description:
        st.markdown(f'<p class="muted">{description}</p>', unsafe_allow_html=True)

def show_profile_photo():
    uploaded = st.session_state.get("home_photo")
    if uploaded is not None:
        st.image(uploaded, width=300)
    elif PROFILE_PHOTO.exists():
        st.image(str(PROFILE_PHOTO), width=300)
    else:
        st.markdown("""
        <div style="width:260px;height:300px;border:2px dashed #a5b4fc;
        border-radius:24px;display:flex;align-items:center;justify-content:center;
        background:rgba(255,255,255,.12);color:white;text-align:center;padding:20px;">
        Add your photo<br><b>assets/profile.jpg</b>
        </div>
        """, unsafe_allow_html=True)

def project_card(title, category, description, tools, uploader_key):
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(f'<div class="project-label">{category}</div>', unsafe_allow_html=True)
    st.markdown(f"### {title}")
    st.markdown(f'<p class="muted">{description}</p>', unsafe_allow_html=True)
    st.markdown("**Tools:** " + tools)
    sample = st.file_uploader(
        "Upload your project screenshot (optional)",
        type=["png", "jpg", "jpeg", "webp"],
        key=uploader_key,
    )
    if sample:
        st.image(sample, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- HOME ----------
if page == "Home":
    left, right = st.columns([1.55, 1], gap="large")
    with left:
        st.markdown(f"""
        <div class="hero">
          <div class="eyebrow">Hello, welcome to my portfolio</div>
          <h1>I'm {NAME}.</h1>
          <p>{TAGLINE}</p>
          <p>I create clean designs, organize data accurately, and build simple,
          user-friendly webpages. I am continuously learning and improving my skills.</p>
        </div>
        """, unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.link_button("Visit my Fiverr profile ↗", FIVERR_URL, use_container_width=True)
        with c2:
            st.button(
                "Explore my work ↓",
                on_click=lambda: st.session_state.update({"portfolio_page": "Portfolio Projects"}),
                use_container_width=True,
            )
    with right:
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        st.markdown("**Add your profile photo**")
        st.file_uploader(
            "Choose a photo for your home page",
            type=["png", "jpg", "jpeg", "webp"],
            key="home_photo",
            label_visibility="collapsed",
        )
        show_profile_photo()
        st.markdown("**Based in:** " + LOCATION)
        st.markdown("**Focus:** Design • Data • Web")

    st.markdown("---")
    heading("What I do", "My services", "Practical digital support for individuals, creators, and small businesses.")
    a, b, c = st.columns(3, gap="medium")
    with a:
        st.markdown("""<div class="panel"><h3>🎨 Graphic Design</h3>
        <p class="muted">Social media posts, flyers, posters, banners, and simple promotional designs using Canva.</p>
        <span class="tag">Canva</span><span class="tag">Visual design</span></div>""", unsafe_allow_html=True)
    with b:
        st.markdown("""<div class="panel"><h3>📊 Data Entry</h3>
        <p class="muted">Accurate data entry, spreadsheet organization, formatting, and document preparation.</p>
        <span class="tag">Excel</span><span class="tag">Google Sheets</span><span class="tag">Word</span></div>""", unsafe_allow_html=True)
    with c:
        st.markdown("""<div class="panel"><h3>💻 Basic Web Development</h3>
        <p class="muted">Simple webpage structure and styling with HTML and CSS.</p>
        <span class="tag">HTML</span><span class="tag">CSS</span></div>""", unsafe_allow_html=True)

    st.markdown("---")
    heading("A little introduction", "A beginner with a focus on quality")
    st.markdown("""
    I am a Computer Engineering student who enjoys creative design and organized,
    detail-focused work. I am building my experience through practice projects and
    continuous learning. My goal is to deliver clear, reliable work and communicate
    professionally with every client.
    """)

# ---------- ABOUT ----------
elif page == "About Me":
    heading("Get to know me", "About Me", "A short introduction, education, and the way I approach my work.")
    st.markdown(f"""
    <div class="panel">
    <h3>Hello! I'm {NAME}</h3>
    <p class="muted">I am a Computer Engineering student based in {LOCATION}, interested in
    graphic design, data entry, and beginner-level web development. I enjoy learning
    digital tools and creating neat, useful results. I am currently growing my portfolio
    through personal practice projects.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Education")
    e1, e2 = st.columns(2)
    with e1:
        st.markdown("""<div class="panel"><h3>Bachelor of Computer Engineering</h3>
        <p class="muted">Sagarmatha Engineering College<br>Tribhuvan University<br>2024 – Present</p></div>""", unsafe_allow_html=True)
    with e2:
        st.markdown("""<div class="panel"><h3>Higher Secondary (+2)</h3>
        <p class="muted">Sunkuda Secondary School, Bajhang<br>Completed 2022</p></div>""", unsafe_allow_html=True)
    st.markdown("### My work values")
    st.write("• Accuracy and attention to detail")
    st.write("• Clean, simple, and organized results")
    st.write("• Willingness to learn and accept feedback")
    st.write("• Clear communication and responsible delivery")

# ---------- SKILLS ----------
elif page == "Skills & Services":
    heading("What I can help with", "Skills & Services", "Services are listed according to my current beginner skill level.")
    a, b, c = st.columns(3, gap="medium")
    with a:
        st.markdown("""<div class="panel"><h3>🎨 Graphic Design</h3>
        <p class="muted">Canva-based design work</p>
        <ul><li>Social media posts</li><li>Flyers and posters</li><li>Simple banners</li><li>Basic promotional graphics</li></ul>
        <b>Tool:</b> Canva</div>""", unsafe_allow_html=True)
    with b:
        st.markdown("""<div class="panel"><h3>📊 Data Entry</h3>
        <p class="muted">Organized data and documents</p>
        <ul><li>Copy-paste data entry</li><li>Excel data organization</li><li>Google Sheets formatting</li><li>MS Word formatting</li></ul>
        <b>Tools:</b> Excel, Sheets, Word</div>""", unsafe_allow_html=True)
    with c:
        st.markdown("""<div class="panel"><h3>💻 Web Development</h3>
        <p class="muted">Basic front-end practice</p>
        <ul><li>HTML page structure</li><li>CSS styling</li><li>Simple webpage layouts</li></ul>
        <b>Tools:</b> HTML, CSS</div>""", unsafe_allow_html=True)
    st.info("Please offer only the services you can confidently complete. Add JavaScript or advanced services only after you have learned and practiced them.")

# ---------- PROJECTS ----------
elif page == "Portfolio Projects":
    heading("Selected practice work", "Portfolio Projects", "Upload screenshots of your own work below. These descriptions are sample project summaries.")
    st.caption("Tip: Use real screenshots of designs, spreadsheets, and webpages you have created. Do not upload sample images as if they were your own completed work.")
    project_card(
        "Social Media Posts, Flyers & Posters",
        "01 / Graphic Design",
        "A Canva practice project focused on clean layouts, readable typography, balanced colors, and promotional content.",
        "Canva",
        "graphic_upload",
    )
    st.markdown("")
    project_card(
        "Excel & Google Sheets Data Entry",
        "02 / Data Entry",
        "A practice spreadsheet project demonstrating structured data entry, clear table formatting, sorting, and organized information.",
        "Microsoft Excel • Google Sheets • MS Word",
        "data_upload",
    )
    st.markdown("")
    project_card(
        "Simple Website Using HTML & CSS",
        "03 / Basic Web Development",
        "A beginner webpage project demonstrating page structure, simple styling, text, images, links, and layout.",
        "HTML • CSS",
        "web_upload",
    )

# ---------- CONTACT ----------
elif page == "Contact":
    heading("Let's connect", "Contact Me", "For project inquiries, collaboration, or freelance opportunities.")
    left, right = st.columns([1, 1], gap="large")
    with left:
        st.markdown(f"""
        <div class="panel">
        <h3>Get in touch</h3>
        <p class="muted">I would be happy to discuss a project and understand what you need.</p>
        <p><b>Location:</b> {LOCATION}</p>
        <p><b>Email:</b> {EMAIL}</p>
        <p><b>Phone:</b> {PHONE}</p>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Message me on Fiverr ↗", FIVERR_URL, use_container_width=True)
    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("### Send an inquiry")
        with st.form("contact_form"):
            visitor_name = st.text_input("Your name")
            visitor_email = st.text_input("Your email")
            message = st.text_area("Project details")
            submitted = st.form_submit_button("Prepare message")
        if submitted:
            if visitor_name and visitor_email and message:
                st.success("Thanks! Copy your message and send it to my email or Fiverr inbox.")
                st.code(f"Name: {visitor_name}\nEmail: {visitor_email}\nMessage: {message}")
            else:
                st.warning("Please fill in all three fields.")
        st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">Designed with care by Dibya Joshi · Personal portfolio</div>', unsafe_allow_html=True)
