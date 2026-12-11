# server.py - Med Observatoire MCP Server - Version ES + AR
from mcp.server import MCPServer
import httpx
import feedparser
from datetime import datetime

mcp = MCPServer("med-observatoire")

TOPICS = {
    "morocco_spain": "Morocco Spain Ceuta Melilla diplomatic crisis",
    "morocco_algeria": "Morocco Algeria border diplomatic crisis",
    "western_sahara": "Western Sahara Morocco Polisario United Nations",
    "rif": "Rif Morocco Rifians protest Nador Al Hoceima",
    "ceuta_melilla": "Ceuta Melilla Morocco Spain migration border",
    "gibraltar_strait": "Strait of Gibraltar security NATO Morocco Spain",
    "med_security": "Mediterranean security Strait Gibraltar migration"
}

RSS_FEEDS = {
    "el_faro_ceuta": "https://elfarodeceuta.es/feed/",
    "el_pais": "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada",
    "hespress": "https://www.hespress.com/feed/",
    "yabiladi": "https://www.yabiladi.com/rss.xml",
    "le360": "https://fr.le360.ma/rss.xml",
}

@mcp.tool()
def get_geopolitical_news(topic: str, limit: int = 10) -> str:
    """Trae ultimas noticias geopoliticas. topic: morocco_spain, morocco_algeria, western_sahara, rif, ceuta_melilla, gibraltar_strait, med_security"""
    query = TOPICS.get(topic, topic)
    url = f"https://api.gdeltproject.org/api/v2/doc/doc?query={query}&mode=artlist&maxrecords={limit}&format=json&sort=datedesc"
    try:
        r = httpx.get(url, timeout=25, follow_redirects=True)
        data = r.json()
        articles = data.get("articles", [])
        if not articles:
            return "No hay noticias ahora sobre este tema en GDELT."
        out = f"--- ULTIMAS NOTICIAS: {topic} | {datetime.now().strftime('%d/%m/%Y %H:%M')} ---\n"
        for a in articles[:limit]:
            out += f"\n• {a.get('title')}\n  Fuente: {a.get('domain')} | {a.get('seendate')}\n  Link: {a.get('url')}\n"
        return out
    except Exception as e:
        return f"Error GDELT: {e}"

@mcp.tool()
def get_rss_news(source: str, limit: int = 8) -> str:
    """Trae noticias de una fuente. source: el_faro_ceuta, el_pais, hespress, yabiladi, le360"""
    feed_url = RSS_FEEDS.get(source)
    if not feed_url:
        return f"Fuente no existe. Disponibles: {list(RSS_FEEDS.keys())}"
    try:
        feed = feedparser.parse(feed_url)
        out = f"--- RSS: {source} ---\n"
        for e in feed.entries[:limit]:
            out += f"\n• {e.title}\n  {e.link}\n  {e.get('published','')}\n"
        return out
    except Exception as e:
        return f"Error RSS: {e}"

@mcp.tool()
def analyze_tension(actor1: str, actor2: str, context: str) -> str:
    """Analisis de tension entre dos actores. Ej: actor1=Marruecos, actor2=España, context=Entrada masiva Ceuta Julio 2026. RESPONDE SIEMPRE EN ESPAÑOL + ARABE FUSHA, SIN DARIJA."""
    return f"""
    === ANALISIS TENSION: {actor1} vs {actor2} ===
    Contexto: {context}
    Fecha: {datetime.now().strftime('%d/%m/%Y')}
    IDIOMA OBLIGATORIO: ESPAÑOL + ARABE FUSHA, SIN DARIJA, SIN FRANCES.
        1. CAUSAS ESTRUCTURALES: Historia, Territorio, Recursos, Estrecho de Gibraltar
        2. DESENCADENANTE INMEDIATO: Que paso ahora?
        3. ACTORES VISIBLES Y OCULTOS: Gobiernos, DGED, DGST, CNI, Argelia, Francia, USA, UE
        4. PRESION INTERNA: {actor1} vs {actor2}
        5. ESTRECHO: Seguridad maritima, OTAN, Migracion
        6. MARGEN DE MANIOBRA: Dialogo posible? Mediador? Escalada?
    Al final, da el mismo analisis en ARABE FUSHA.
    """

@mcp.tool()
def predict_scenarios(crisis: str, horizon: str = "3 meses") -> str:
    """Prediccion de 3 escenarios para una crisis. Ej: crisis=Crisis Marruecos-España Ceuta. RESPONDE EN ESPAÑOL + ARABE FUSHA."""
    return f"""
    === PREDICCION - CRISIS: {crisis} ===
    Horizonte: {horizon} | Fecha: {datetime.now().strftime('%d/%m/%Y')}
    IDIOMA OBLIGATORIO: ESPAÑOL + ARABE FUSHA, SIN DARIJA.
    ESCENARIO 1 - ESCALADA CONTROLADA (25%): Subida verbal, llamada a embajador, cierre parcial.
    ESCENARIO 2 - STATU QUO TENSO [EL MAS PROBABLE] (50%): Ni guerra ni paz, negociaciones en secreto.
    ESCENARIO 3 - DESACTIVACION (25%): Acuerdo discreto, visita oficial, cooperacion en seguridad.
    INDICADORES: Declaraciones oficiales, Movimientos militares, Medios estatales, Cierre fronteras, UE/USA/ONU, Redes sociales Rif/Sahara/Ceuta.
    Al final, repite en ARABE FUSHA.
    """

@mcp.tool()
def daily_briefing_med() -> str:
    """Briefing de la mañana para Med Observatoire. TODO EN ESPAÑOL + ARABE FUSHA."""
    return """
    Para hacer el briefing del dia:
        1. Llama a get_geopolitical_news para: morocco_spain, morocco_algeria, western_sahara, rif, ceuta_melilla, gibraltar_strait
        2. Llama a get_rss_news para: el_faro_ceuta, hespress
        3. Haz sintesis: QUE PASO / POR QUE ES IMPORTANTE / QUE PUEDE PASAR
        4. Termina con un post Instagram para @medobservatoire, en ESPAÑOL + ARABE FUSHA UNICAMENTE, SIN DARIJA, SIN FRANCES, neutro y con fuentes.
    Estructura del post:
    🇪🇸 ESPAÑOL: Titulo + 3 puntos + Hashtags
    🇲🇦 العربية: العنوان + 3 نقاط + هاشتاغات
        5. Da un score de tension /10 para cada dossier.
    """

@mcp.tool()
def tension_score(dossier: str) -> str:
    """Score de tension 1-10. dossier: morocco_spain, morocco_algeria, western_sahara, rif, ceuta_melilla. RESPONDE EN ESPAÑOL + ARABE FUSHA."""
    return f"""
    Para calcular el score para {dossier}:
    1-3: Calma, 4-6: Tension verbal, 7-8: Crisis diplomatica, 9-10: Ruptura / riesgo militar.
    Da el score + 3 razones + 1 indicador a seguir mañana.
    TODO EN ESPAÑOL + ARABE FUSHA, SIN DARIJA.
    """

@mcp.tool()
def instagram_post(topic: str) -> str:
    """Genera un post Instagram listo para publicar sobre un tema. Ej: topic=Ceuta. SIEMPRE EN ESPAÑOL + ARABE FUSHA."""
    return f"""
    Genera un post Instagram para @medobservatoire sobre: {topic}
    REGLAS OBLIGATORIAS:
        - Solo ESPAÑOL + ARABE FUSHA, prohibido Darija, prohibido Frances
        - Neutro, con fuentes, sin propaganda
        - Formato:
    🇪🇸 TITULO EN ESPAÑOL
    Texto corto en español, 3 datos clave.
    Hashtags en español: #Ceuta #Marruecos #España #Estrecho #Mediterraneo #MedObservatoire
    ---
    🇲🇦 العنوان بالعربية
    نص قصير بالعربية الفصحى، 3 معلومات أساسية.
    هاشتاغات بالعربية: #سبتة #المغرب #إسبانيا #مضيق_جبل_طارق #المتوسط #مرصد_المتوسط
        - Al final: Fuente: GDELT / RSS
    """

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
