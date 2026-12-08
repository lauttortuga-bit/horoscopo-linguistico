import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Tu escuela lingüística",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- ESTILO ----------

st.markdown("""
<style>
.stApp {
    color: white;
    background-color: #07091b;
    background-image:
      radial-gradient(circle at 18% 22%, rgba(113, 140, 255, .20) 0 1px, transparent 2px),
      radial-gradient(circle at 78% 30%, rgba(188, 160, 255, .22) 0 1px, transparent 2px),
      radial-gradient(circle at 42% 78%, rgba(110, 170, 255, .18) 0 1px, transparent 2px),
      radial-gradient(circle at 88% 82%, rgba(190, 160, 255, .20) 0 1px, transparent 2px),
      linear-gradient(135deg, #07091b 0%, #10102c 48%, #090b20 100%);
    background-attachment: fixed;
}
header[data-testid="stHeader"] {
    background: transparent;
}
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    position: relative;
    z-index: 1;
}
/* Fondo general: constelaciones luminosas azul-violeta (consulta y resultado). */
.stApp:not(:has(.hero)) {
    background-image:
      radial-gradient(circle at 12% 18%, rgba(176, 190, 255, .95) 0 1px, transparent 2px),
      radial-gradient(circle at 25% 38%, rgba(135, 157, 255, .8) 0 1.5px, transparent 3px),
      radial-gradient(circle at 74% 17%, rgba(205, 175, 255, .9) 0 1px, transparent 2px),
      radial-gradient(circle at 86% 48%, rgba(146, 165, 255, .85) 0 1.5px, transparent 3px),
      radial-gradient(circle at 56% 76%, rgba(197, 184, 255, .8) 0 1px, transparent 2px),
      radial-gradient(circle at 8% 82%, rgba(140, 167, 255, .8) 0 1px, transparent 2px),
      linear-gradient(135deg, #07091b 0%, #11102e 52%, #090b20 100%);
    background-attachment: fixed;
}
/* Portada: mapa celeste con conexiones doradas. */
.stApp:has(.hero) {
    background-color: #07091b;
    background-image:
      url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 800'%3E%3Cg fill='none' stroke='%23c9a96e' stroke-opacity='.48' stroke-width='1.2'%3E%3Cpath d='M65 140 L145 90 L215 150 L290 105 L360 175 M710 95 L790 150 L875 105 L955 175 L1090 120 M120 560 L205 490 L285 535 L355 455 L430 510 M690 570 L765 490 L850 545 L930 455 L1050 520 M475 270 L545 220 L625 275 L700 210'/%3E%3Cpath d='M215 150 L250 245 L360 175 M875 105 L850 245 L955 175 M285 535 L310 650 L430 510 M850 545 L880 650 L1050 520'/%3E%3C/g%3E%3Cg fill='%23f0d9a2'%3E%3Ccircle cx='65' cy='140' r='3'/%3E%3Ccircle cx='145' cy='90' r='2.5'/%3E%3Ccircle cx='215' cy='150' r='3.5'/%3E%3Ccircle cx='290' cy='105' r='2.5'/%3E%3Ccircle cx='360' cy='175' r='3'/%3E%3Ccircle cx='710' cy='95' r='3'/%3E%3Ccircle cx='790' cy='150' r='2.5'/%3E%3Ccircle cx='875' cy='105' r='3.5'/%3E%3Ccircle cx='955' cy='175' r='2.5'/%3E%3Ccircle cx='1090' cy='120' r='3'/%3E%3Ccircle cx='120' cy='560' r='2.5'/%3E%3Ccircle cx='205' cy='490' r='3'/%3E%3Ccircle cx='285' cy='535' r='2.5'/%3E%3Ccircle cx='355' cy='455' r='3.5'/%3E%3Ccircle cx='430' cy='510' r='2.5'/%3E%3Ccircle cx='690' cy='570' r='2.5'/%3E%3Ccircle cx='765' cy='490' r='3'/%3E%3Ccircle cx='850' cy='545' r='2.5'/%3E%3Ccircle cx='930' cy='455' r='3.5'/%3E%3Ccircle cx='1050' cy='520' r='2.5'/%3E%3Ccircle cx='475' cy='270' r='2.5'/%3E%3Ccircle cx='545' cy='220' r='3'/%3E%3Ccircle cx='625' cy='275' r='2.5'/%3E%3Ccircle cx='700' cy='210' r='3'/%3E%3C/g%3E%3C/svg%3E"),
      radial-gradient(circle at 20% 20%, rgba(194, 160, 102, .12), transparent 32%),
      linear-gradient(135deg, #080a1c 0%, #11102a 55%, #080b20 100%);
    background-size: cover, auto, auto;
    background-attachment: fixed;
}
.hero {
    min-height: 390px;
    border-radius: 22px;
    background:
      linear-gradient(rgba(8,7,25,.25), rgba(8,7,25,.78)),
      url("https://images.unsplash.com/photo-1462331940025-496dfbfc7564")
      center/cover no-repeat;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 35px;
    border: 1px solid rgba(218, 190, 133, .35);
    box-shadow: 0 0 35px rgba(180, 145, 90, .12);
}
.hero h1 {
    color: white;
    font-size: clamp(35px, 6vw, 68px);
    letter-spacing: 4px;
    text-shadow: 0 0 25px #b89aff;
}
.hero p {
    color: #e1d8ff;
    font-size: 18px;
    letter-spacing: 2px;
}
.stButton > button {
    background: #7952a8;
    color: white;
    border: 1px solid #c7a9ff;
    border-radius: 25px;
    transition: all .25s ease;
}
.stButton > button:hover {
    border-color: #e3d5ff;
    box-shadow: 0 0 18px rgba(164, 135, 255, .45);
    transform: translateY(-2px);
}
h1, h2, h3, p, label, .stMarkdown {
    text-shadow: 0 1px 8px rgba(0, 0, 0, .28);
}
@media (prefers-reduced-motion: no-preference) {
    .stApp:not(:has(.hero)) {
        animation: constellationGlow 9s ease-in-out infinite alternate;
    }
    @keyframes constellationGlow {
        from { filter: brightness(.96); }
        to { filter: brightness(1.08); }
    }
}


/* Transiciones cinematográficas recuperadas */
@keyframes entradaCine {
    from { opacity: 0; transform: translateY(24px) scale(.985); filter: blur(5px); }
    to   { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
}
@keyframes revelar {
    0% { opacity: 0; letter-spacing: 12px; filter: blur(12px); }
    100% { opacity: 1; letter-spacing: 2px; filter: blur(0); }
}
@keyframes resplandor {
    0%, 100% { box-shadow: 0 0 18px rgba(166,119,255,.12); }
    50% { box-shadow: 0 0 38px rgba(166,119,255,.30); }
}
.block-container {
    animation: entradaCine .85s cubic-bezier(.2,.75,.25,1) both;
}
.hero {
    position: relative;
    overflow: hidden;
    animation: resplandor 6s ease-in-out infinite;
}
.hero h1 { animation: revelar 1.25s ease-out both; }
.hero p { animation: entradaCine 1.1s .25s both; }
[data-testid="stImage"] img {
    border-radius: 18px;
    border: 1px solid rgba(211,190,255,.28);
    box-shadow: 0 16px 45px rgba(0,0,0,.35);
    animation: entradaCine 1s .12s both;
}
.stButton > button {
    transition: all .25s ease;
    box-shadow: 0 5px 22px rgba(121,82,168,.22);
}
.stButton > button:hover {
    transform: translateY(-3px);
    border-color: #e2d2ff;
    box-shadow: 0 9px 30px rgba(160,115,230,.38);
}
.resultado-titulo {
    padding: 22px 26px;
    margin: 12px 0 22px;
    border: 1px solid rgba(199,169,255,.3);
    border-radius: 18px;
    background: linear-gradient(115deg, rgba(121,82,168,.25), rgba(17,14,39,.7));
    animation: entradaCine .9s both;
}
.resultado-titulo .eyebrow {
    color: #cbb5ff;
    text-transform: uppercase;
    letter-spacing: 3px;
    font-size: 12px;
}
.resultado-titulo .nombre-ficticio {
    display: block;
    margin: 8px 0 10px;
    color: #f4d99a;
    font-size: clamp(30px, 5vw, 52px);
    font-weight: 900;
    letter-spacing: 5px;
    line-height: 1.12;
    text-transform: uppercase;
    text-shadow: 0 0 10px rgba(244,217,154,.55), 0 0 26px rgba(188,145,255,.5);
    animation: revelar 1.1s ease-out both;
}
.resultado-titulo h1 {
    margin: 8px 0 0;
    color: white;
    font-size: clamp(28px, 4vw, 46px);
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ---------- DATOS DE LAS ESCUELAS ----------
# Las fechas se comparan como mes y día.
# El intervalo de Escorpio es provisional:
# 28 al 30 de octubre, pendiente de confirmación.

escuelas = [
    {
        "nombre": "Gramática Generativa",
        "representantes": "Noam Chomsky (1957)",
        "inicio": (2, 24), "fin": (3, 25),
        "personalidad": "Rebelde, innovador, competitivo y revolucionario.",
        "descripcion": (
            "Cuestiona las perspectivas conductistas y propone estudiar "
            "la capacidad innata del ser humano para adquirir el lenguaje."
        ),
        "caracteristicas": [
            "Siempre busca nuevas explicaciones.",
            "No teme contradecir las teorías dominantes.",
            "Confía en sus propias hipótesis.",
            "Puede ser demasiado desafiante y radical."
        ],
        "signo": "nomsky",
        "emoji_personalidad": "🧠",
        "imagen": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Gramática Tradicional / Normativa",
        "representantes": "Real Academia Española, Andrés Bello",
        "inicio": (3, 26), "fin": (4, 23),
        "personalidad": "Conservador, paciente, disciplinado y meticuloso.",
        "descripcion": (
            "Busca establecer reglas, conservar estructuras gramaticales "
            "y proporcionar criterios para el uso correcto de la lengua."
        ),
        "caracteristicas": [
            "Valora las normas y las tradiciones.",
            "Es metódico y cuidadoso.",
            "Busca mantener el orden lingüístico.",
            "Puede mostrarse resistente a los cambios."
        ],
        "signo": "andbell",
        "emoji_personalidad": "📜",
        "imagen": "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Sociolingüística Variacionista",
        "representantes": "William Labov (1963)",
        "inicio": (4, 24), "fin": (5, 28),
        "personalidad": "Sociable, curioso, adaptable y comunicativo.",
        "descripcion": (
            "Estudia cómo factores sociales, geográficos y contextuales "
            "influyen en las variaciones lingüísticas."
        ),
        "caracteristicas": [
            "Se interesa por las distintas maneras de hablar.",
            "Es observador de las comunidades.",
            "Se adapta a diferentes contextos.",
            "Encuentra diferencias y semejanzas."
        ],
        "signo": "willov",
        "emoji_personalidad": "🗣️",
        "imagen": "https://images.unsplash.com/photo-1529156069898-49953e39b3ac?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Lingüística Histórica y Filología Comparada",
        "representantes": "Franz Bopp, Ramón Menéndez Pidal (1816)",
        "inicio": (5, 29), "fin": (6, 30),
        "personalidad": "Nostálgico, sensible, protector y conectado con sus raíces.",
        "descripcion": (
            "Investiga el origen, la evolución y el parentesco de las "
            "lenguas, conservando testimonios de su pasado."
        ),
        "caracteristicas": [
            "Tiene una fuerte conexión con la historia.",
            "Protege el patrimonio lingüístico.",
            "Busca reconstruir aquello que se ha perdido.",
            "Puede idealizar las formas antiguas."
        ],
        "signo": "pifranz",
        "emoji_personalidad": "🏛️",
        "imagen": "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Retórica Clásica y Estilística",
        "representantes": "Aristóteles, Quintiliano, Dámaso Alonso",
        "inicio": (7, 1), "fin": (8, 29),
        "personalidad": "Carismático, expresivo, creativo y teatral.",
        "descripcion": (
            "La Retórica estudia cómo construir discursos persuasivos "
            "y eficaces; la Estilística estudia la expresividad y los "
            "recursos del lenguaje."
        ),
        "caracteristicas": [
            "Disfruta de la elocuencia.",
            "Tiene facilidad para persuadir y emocionar.",
            "Busca destacar mediante la expresión.",
            "Puede preocuparse demasiado por la apariencia del discurso."
        ],
        "signo": "arisquinta",
        "emoji_personalidad": "🎭",
        "imagen": "https://images.unsplash.com/photo-1519682337058-a94d519337bc?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Estructuralismo Europeo y Descriptivismo",
        "representantes": "Ferdinand de Saussure, Leonard Bloomfield (1916)",
        "inicio": (8, 30), "fin": (9, 28),
        "personalidad": "Analítico, ordenado, preciso y perfeccionista.",
        "descripcion": (
            "Estudia la lengua como un sistema de relaciones entre "
            "elementos y analiza estructuras lingüísticas a partir de datos."
        ),
        "caracteristicas": [
            "Clasifica y organiza los elementos.",
            "Busca patrones y relaciones.",
            "Es riguroso en sus observaciones.",
            "Puede concentrarse demasiado en los detalles."
        ],
        "signo": "Sausséon",
        "emoji_personalidad": "🧩",
        "imagen": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Pragmática y Teoría de los Actos de Habla",
        "representantes": "J. L. Austin, John Searle, H. P. Grice (1955)",
        "inicio": (9, 29), "fin": (10, 27),
        "personalidad": "Diplomático, sociable, equilibrado y perspicaz.",
        "descripcion": (
            "Estudia cómo interpretamos los enunciados según el contexto, "
            "las intenciones y las circunstancias comunicativas."
        ),
        "caracteristicas": [
            "Considera las intenciones de los hablantes.",
            "Busca comprender lo que realmente se quiere comunicar.",
            "Es hábil interpretando indirectas.",
            "Puede depender demasiado del contexto."
        ],
        "signo": "Austrel",
        "emoji_personalidad": "💬",
        "imagen": "https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Análisis Crítico del Discurso",
        "representantes": "Teun A. van Dijk, Michel Foucault, Norman Fairclough (1989)",
        "inicio": (10, 28), "fin": (10, 30),
        "personalidad": "Intenso, desconfiado, observador y profundo.",
        "descripcion": (
            "Investiga las relaciones entre lenguaje, ideología, poder "
            "y desigualdad social."
        ),
        "caracteristicas": [
            "Busca significados implícitos.",
            "Cuestiona las estructuras de poder.",
            "Analiza discursos aparentemente inocentes.",
            "Puede ser excesivamente suspicaz."
        ],
        "signo": "Foucarius",
        "emoji_personalidad": "🔎",
        "imagen": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Tipología Lingüística y Lingüística Antropológica",
        "representantes": "Joseph Greenberg, Edward Sapir, Benjamin Whorf (1911)",
        "inicio": (10, 31), "fin": (11, 29),
        "personalidad": "Aventurero, independiente, filosófico y explorador.",
        "descripcion": (
            "Compara lenguas de diferentes regiones y estudia sus "
            "estructuras y sus relaciones con la cultura y el pensamiento."
        ),
        "caracteristicas": [
            "Se interesa por culturas diferentes.",
            "Busca patrones universales y particularidades.",
            "Tiene una mentalidad abierta.",
            "Puede generalizar demasiado."
        ],
        "signo": "Sapherion",
        "emoji_personalidad": "🌍",
        "imagen": "https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Lexicografía y Lingüística de Corpus",
        "representantes": "María Moliner, Julio Casares",
        "inicio": (11, 30), "fin": (12, 25),
        "personalidad": "Organizado, trabajador, responsable y práctico.",
        "descripcion": (
            "La Lexicografía organiza y describe el vocabulario mediante "
            "diccionarios; la Lingüística de Corpus estudia grandes "
            "conjuntos de textos para identificar patrones de uso."
        ),
        "caracteristicas": [
            "Es metódico y sistemático.",
            "Valora la precisión documental.",
            "Construye herramientas de consulta.",
            "Puede ser demasiado minucioso."
        ],
        "signo": "Molineris",
        "emoji_personalidad": "📚",
        "imagen": "https://images.unsplash.com/photo-1455390582262-044cdead277a?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Lingüística Computacional y Procesamiento del Lenguaje Natural",
        "representantes": "PLN (50')",
        "inicio": (12, 26), "fin": (1, 29),
        "personalidad": "Innovador, independiente, tecnológico y visionario.",
        "descripcion": (
            "Combina conocimientos lingüísticos e informática para "
            "desarrollar sistemas capaces de procesar, analizar y generar "
            "lenguaje humano."
        ),
        "caracteristicas": [
            "Piensa fuera de lo convencional.",
            "Busca automatizar procesos.",
            "Se interesa por la inteligencia artificial.",
            "Puede priorizar la eficiencia sobre los matices humanos."
        ],
        "signo": "Chomtrix",
        "emoji_personalidad": "🤖",
        "imagen": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1800&q=85"
    },
    {
        "nombre": "Lingüística Cognitiva y Semántica de Prototipos",
        "representantes": "George Lakoff, Eleanor Rosch (70')",
        "inicio": (1, 30), "fin": (2, 23),
        "personalidad": "Imaginativo, intuitivo, sensible y soñador.",
        "descripcion": (
            "Estudia cómo nuestras experiencias y procesos mentales "
            "influyen en el lenguaje y cómo organizamos categorías "
            "alrededor de ejemplos representativos."
        ),
        "caracteristicas": [
            "Tiene una imaginación amplia.",
            "Busca conexiones entre conceptos.",
            "Comprende el lenguaje mediante experiencias y asociaciones.",
            "Puede ser demasiado interpretativo o subjetivo."
        ],
        "signo": "Lakophis",
        "emoji_personalidad": "💡",
        "imagen": "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?auto=format&fit=crop&w=1800&q=85"
    }
]

# ---------- BUSCAR ESCUELA POR FECHA ----------

def encontrar_escuela(fecha):
    dia_mes = (fecha.month, fecha.day)

    for escuela in escuelas:
        inicio = escuela["inicio"]
        fin = escuela["fin"]

        # Intervalos que cruzan diciembre y enero
        if inicio > fin:
            coincide = dia_mes >= inicio or dia_mes <= fin
        else:
            coincide = inicio <= dia_mes <= fin

        if coincide:
            return escuela

    return None

# ---------- PORTADA ----------

if "pagina" not in st.session_state:
    st.session_state.pagina = "Inicio"

if st.session_state.pagina == "Inicio":

    st.markdown("""
    <div class="hero">
        <h1>¿QUÉ ESCUELA LINGÜÍSTICA ERES?</h1>
        <p>DOCE ESCUELAS · DOCE PERSONALIDADES</p>
        <p>Tu fecha de nacimiento revela tu identidad lingüística.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    _, centro, _ = st.columns([1, 2, 1])

    with centro:
        if st.button("✦ DESCUBRIR MI ESCUELA ✦",
                     use_container_width=True):
            st.session_state.pagina = "Consulta"
            st.rerun()

# ---------- CONSULTA DE FECHA ----------

elif st.session_state.pagina == "Consulta":

    st.title("🔮 Descubre tu escuela lingüística")
    st.markdown(
        "<p style='color:#cbb5ff;letter-spacing:1px'>DOCE CAMINOS DEL LENGUAJE · UNA IDENTIDAD POR DESCUBRIR</p>",
        unsafe_allow_html=True
    )
    st.write("Selecciona tu fecha de nacimiento:")

    fecha = st.date_input(
        "Fecha de nacimiento",
        value=date(2000, 1, 1),
        min_value=date(1920, 1, 1),
        max_value=date.today(),
        format="DD/MM/YYYY"
    )

    if st.button("REVELAR MI ESCUELA", use_container_width=True):
        st.session_state.resultado = encontrar_escuela(fecha)
        st.session_state.fecha_consultada = fecha
        st.session_state.pagina = "Resultado"
        st.rerun()

    if st.button("← Volver a portada"):
        st.session_state.pagina = "Inicio"
        st.rerun()

# ---------- RESULTADO ----------

elif st.session_state.pagina == "Resultado":

    escuela = st.session_state.resultado
    fecha = st.session_state.fecha_consultada

    if escuela:
        st.caption(f"Tu fecha: {fecha.strftime('%d/%m/%Y')}")

        st.markdown(
            f"""
            <div class="resultado-titulo">
                <div class="eyebrow">TU IDENTIDAD LINGÜÍSTICA</div>
                <div class="nombre-ficticio">✦ {escuela['signo']} ✦</div>
                <h1>{escuela['nombre']}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.image(escuela["imagen"], use_container_width=True)

        st.markdown("---")
        st.subheader(f"Personalidad {escuela['emoji_personalidad']}")
        st.write(escuela["personalidad"])

        st.subheader("¿Qué significa tu escuela?")
        st.write(escuela["descripcion"])

        st.subheader("Tus características")
        for caracteristica in escuela["caracteristicas"]:
            st.markdown(f"- {caracteristica}")

        st.subheader("Representantes")
        st.write(escuela["representantes"])

    else:
        st.warning("No encontramos una escuela para esa fecha.")

    st.divider()

    if st.button("↻ Probar otra fecha", use_container_width=True):
        st.session_state.pagina = "Consulta"
        st.rerun()

    if st.button("⌂ Volver al inicio"):
        st.session_state.pagina = "Inicio"
        st.rerun()


# ---------- REFERENCIAS Y CRITERIOS DEL HORÓSCOPO ----------

with st.expander("📚 Referencias de investigación y criterios del horóscopo"):
    st.markdown("### Referencias")
    st.markdown(
        """
        1. **Centro Virtual Cervantes (Instituto Cervantes).**
           *Diccionario de términos clave de ELE.* Centro Virtual Cervantes,
           Instituto Cervantes.
           [Consultar recurso](https://cvc.cervantes.es/ensenanza/biblioteca_ele/diccio_ele/indice.htm)

        2. **Enciclopedia Lingüística Hispánica / Portal de Lingüística
           (UNAM – Instituto de Investigaciones Filológicas).** "
           *Publicaciones y recursos de lingüística.* Instituto de Investigaciones
           Filológicas, Universidad Nacional Autónoma de México.
           [Consultar recurso](https://www.iifilologicas.unam.mx/index.php/publicaciones/linguistica)

        3. **Portal de Revistas Científicas y Arbitradas (SciELO México /
           Redalyc — Área de Lingüística y Filología).** "
           *Colección de revistas de Lingüística y Literatura.* SciELO México,
           Universidad Nacional Autónoma de México.
           [Consultar colección](https://www.scielo.org.mx/scielo.php?script=sci_subject&lng=es)
        """
    )

    st.markdown("### Criterios de asignación")
    st.markdown(
        """
        - **Dato de entrada:** se utiliza el día y el mes de nacimiento; el año
          no interviene en la asignación.
        - **Rangos de fechas:** el calendario de este proyecto está dividido en
          12 intervalos. Cada intervalo corresponde a una escuela lingüística
          y a uno de los nombres ficticios que sustituyen a los signos
          zodiacales tradicionales.
        - **Correspondencia:** la fecha seleccionada se compara con los
          intervalos definidos en el programa. Cuando coincide con uno,
          se muestra la escuela, su descripción, sus características y sus
          representantes.
        - **Construcción de las personalidades:** los rasgos son una
          interpretación creativa para relacionar conceptos de las escuelas
          lingüísticas con el formato de un horóscopo.
        - **Alcance:** se trata de una actividad lúdica y educativa, no de una
          clasificación científica de la personalidad ni de una prueba
          psicológica. Las fuentes se ofrecen como punto de partida para la
          investigación lingüística; no validan científicamente el horóscopo.
        """
    )

    st.markdown("### Calendario utilizado")
    filas_calendario = []
    for escuela in escuelas:
        inicio = escuela["inicio"]
        fin = escuela["fin"]
        rango = (
            f"{inicio[1]:02d}/{inicio[0]:02d} – "
            f"{fin[1]:02d}/{fin[0]:02d}"
        )
        filas_calendario.append({
            "Nombre": escuela["signo"],
            "Escuela lingüística": escuela["nombre"],
            "Rango de fechas (día/mes)": rango
        })
    st.dataframe(filas_calendario, use_container_width=True, hide_index=True)

