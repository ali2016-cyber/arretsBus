from pathlib import Path
import base64
import streamlit as st

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="BusOpti — Smart Bus Stop Planning",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def load_image_base64(filename: str) -> str | None:
    """Load an image located next to this script as a base64 string."""
    img_path = Path(__file__).parent / filename
    if not img_path.exists():
        return None
    return base64.b64encode(img_path.read_bytes()).decode("utf-8")


def render_html(html: str) -> None:
    """Render raw HTML safely in Streamlit without triggering Markdown code blocks.

    Streamlit's Markdown parser treats lines indented by 4+ spaces as code blocks,
    so stripping leading whitespace and empty lines guarantees proper HTML rendering.
    """
    cleaned = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


hero_img_b64 = load_image_base64("hero_bus.png")

if "started" not in st.session_state:
    st.session_state.started = False


def start_free() -> None:
    st.session_state.started = True


# ---------------------------------------------------------------------------
# Custom CSS (faithful to the BusOpti frosted-glass mint mockup)
# ---------------------------------------------------------------------------
with open("styling/style-app.css", "r", encoding="utf-8") as f:
    content = f.read()
    f.close()
render_html(content)

# ---------------------------------------------------------------------------
# Inline SVGs (single-line, zero indentation issues)
# ---------------------------------------------------------------------------
LOGO_SVG = (
    '<svg viewBox="0 0 42 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
    '<defs><linearGradient id="pinGrad" x1="21" y1="0" x2="21" y2="48" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#17a63e"/><stop offset="100%" stop-color="#047a27"/>'
    '</linearGradient></defs>'
    '<path d="M21 0C9.954 0 1 8.954 1 20C1 33.4 18.08 46.22 19.86 47.52C20.54 48.02 21.46 48.02 '
    '22.14 47.52C23.92 46.22 41 33.4 41 20C41 8.954 32.046 0 21 0Z" fill="url(#pinGrad)"/>'
    '<circle cx="21" cy="19.5" r="14" fill="rgba(255,255,255,0.08)"/>'
    '<rect x="12.5" y="10.5" width="17" height="15.5" rx="3.5" fill="none" stroke="#FFFFFF" stroke-width="2.2"/>'
    '<rect x="14.5" y="13.5" width="13" height="6.2" rx="1.2" fill="#FFFFFF"/>'
    '<circle cx="15.8" cy="22.8" r="1.35" fill="#FFFFFF"/>'
    '<circle cx="26.2" cy="22.8" r="1.35" fill="#FFFFFF"/>'
    '<rect x="14.2" y="26.2" width="3.2" height="2.6" rx="1" fill="#FFFFFF"/>'
    '<rect x="24.6" y="26.2" width="3.2" height="2.6" rx="1" fill="#FFFFFF"/>'
    '<rect x="17.8" y="11.8" width="6.4" height="1.1" rx="0.5" fill="#FFFFFF"/>'
    '</svg>'
)

HAMBURGER_SVG = (
    '<svg width="26" height="20" viewBox="0 0 26 20" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
    '<line x1="2" y1="3" x2="24" y2="3" stroke="#0b5d22" stroke-width="3" stroke-linecap="round"/>'
    '<line x1="2" y1="10" x2="24" y2="10" stroke="#0b5d22" stroke-width="3" stroke-linecap="round"/>'
    '<line x1="2" y1="17" x2="24" y2="17" stroke="#0b5d22" stroke-width="3" stroke-linecap="round"/>'
    '</svg>'
)

# ---------------------------------------------------------------------------
# Floating Glassmorphic Navbar (Single Flexbox Row — Always Responsive)
# ---------------------------------------------------------------------------
auth = """
        <a href="inscription" target="_self">S'inscrire</a>
        <a href="connextion" target="_self">Se connecter</a>
        """
if "est_connecte" in st.session_state.keys():
    if not st.session_state["est_connecte"]:
        auth = """
        <a href="inscription" target="_self">S'inscrire</a>
        <a href="connextion" target="_self">Se connecter</a>
        """
    else:
        auth ="""
        <a href="Deconecte" target="_self">Deconecte</a>
        """

render_html(
    f"""
    <nav class="navbar-pill" aria-label="Navigation principale">
    <div class="brand-group">
    <div class="brand-logo">{LOGO_SVG}</div>
    <div class="brand-text">
    <div class="brand-name"><span class="bus">Bus</span><span class="opti">Opti</span></div>
    <div class="brand-tagline">Smart Bus Stop Planning</div>
    </div>
    </div>
    <details class="nav-menu">
    <summary aria-label="Ouvrir le menu">{HAMBURGER_SVG}</summary>
    <div class="nav-dropdown">
    <a href="#accueil">Accueil</a>
    {auth}
    <a href="#contact">Contact</a>
    </div>
    </details>
    </nav>
    """
)

# ---------------------------------------------------------------------------
# Hero Illustration
# ---------------------------------------------------------------------------
if hero_img_b64:
    render_html(
        f"""
        <div id="accueil" class="hero-visual">
        <img src="data:image/png;base64,{hero_img_b64}" alt="Illustration BusOpti avec bus électrique et carte d'arrêts optimisés"/>
        </div>
        """
    )
else:
    st.info(
        "Placez le fichier `hero_bus.png` dans le même dossier que `app.py` "
        "pour afficher l'illustration principale du bus."
    )

# ---------------------------------------------------------------------------
# Headline & Subheadline
# ---------------------------------------------------------------------------
render_html(
    """
    <div class="hero-copy">
    <h1 class="hero-title">
    Optimisez vos arrêts<br/>
    de bus avec l'<span class="ia-highlight">IA<svg class="ia-underline" viewBox="0 0 88 14" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M3 10.5C24 4.2 58 2.8 85 4.8" stroke="#f5b800" stroke-width="4.2" stroke-linecap="round"/></svg></span>
    </h1>
    <p class="hero-subtitle">
    Pour les écoles et les entreprises, BusOpti vous aide à choisir
    les meilleurs arrêts de bus grâce à l’intelligence artificielle.
    </p>
    </div>
    """
)

# ---------------------------------------------------------------------------
# Centered Glassmorphic CTA Button (styled directly via div[data-testid="stButton"])
# ---------------------------------------------------------------------------
st.button("Commencer gratuitement   →", key="cta_start", on_click=start_free, width="stretch")

# Interactive response after clicking CTA

#if st.session_state.started:
#    render_html(
#        """
#       <div class="onboarding-card">
#        <h4>Bienvenue sur BusOpti !</h4>
#        <p>Importez les adresses de vos élèves ou collaborateurs pour générer automatiquement des arrêts de bus optimisés.</p>
#        </div>
#        """
#    )
#    uploaded = st.file_uploader(
#        "Importer un fichier CSV d'adresses (optionnel)",
#        type=["csv"],
#        label_visibility="visible",
#    )
#    if uploaded is not None:
#       st.success(f"Fichier « {uploaded.name} » chargé avec succès.")
