# server.py - Med Observatoire MCP Server - Version 2.x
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
    """Jib akher akhbar geopolitique. topic: morocco_spain, morocco_algeria, western_sahara, rif, ceuta_melilla, gibraltar_strait, med_security"""
    query = TOPICS.get(topic, topic)
    url = f"https://api.gdeltproject.org/api/v2/doc/doc?query={query}&mode=artlist&maxrecords={limit}&format=json&sort=datedesc"
    try:
        r = httpx.get(url, timeout=25, follow_redirects=True)
        data = r.json()
        articles = data.get("articles", [])
        if not articles:
            return "Makaynch akhbar daba 3la had topic f GDELT."
        out = f"--- AKHER AKHBAR: {topic} | {datetime.now().strftime('%d/%m/%Y %H:%M')} ---\n"
        for a in articles[:limit]:
            out += f"\n• {a.get('title')}\n  Source: {a.get('domain')} | {a.get('seendate')}\n  Link: {a.get('url')}\n"
        return out
    except Exception as e:
        return f"Erreur GDELT: {e}"

@mcp.tool()
def get_rss_news(source: str, limit: int = 8) -> str:
    """Jib akhbar mn source. source: el_faro_ceuta, el_pais, hespress, yabiladi, le360"""
    feed_url = RSS_FEEDS.get(source)
    if not feed_url:
        return f"Source makaynch. Kaynin: {list(RSS_FEEDS.keys())}"
    try:
        feed = feedparser.parse(feed_url)
        out = f"--- RSS: {source} ---\n"
        for e in feed.entries[:limit]:
            out += f"\n• {e.title}\n  {e.link}\n  {e.get('published','')}\n"
        return out
    except Exception as e:
        return f"Erreur RSS: {e}"

@mcp.tool()
def analyze_tension(actor1: str, actor2: str, context: str) -> str:
    """Tahlil tawattor bin jouj atraf. Ex: actor1=Maroc, actor2=Espagne, context=Entree massive Ceuta Juillet 2026"""
    return f"""
    === ANALYSE TENSION: {actor1} vs {actor2} ===
    Contexte: {context}
    Date: {datetime.now().strftime('%d/%m/%Y')}
        1. CAUSES STRUCTURELLES: Histoire, Territoire, Ressources, Detroit Gibraltar
        2. DECLENCHEUR IMMEDIAT: Chno w9a3 daba?
        3. ACTEURS VISIBLES ET CACHES: Gouvernements, DGED, DGST/DGSN, CNI, Algerie, France, USA, UE
        4. PRESSION INTERNE: {actor1} vs {actor2} - Chno baghi cha3b? Chno baghi nizam?
        5. ENJEUX DETROIT: Securite maritime, NATO, Migration
        6. MARGE DE MANOEUVRE: Dialogue possible? Mediateur? Escalade?
    """

@mcp.tool()
def predict_scenarios(crisis: str, horizon: str = "3 mois") -> str:
    """Tawa9o3 3 scenarios l azma. Ex: crisis=Crise Maroc-Espagne Ceuta"""
    return f"""
    === PREDICTION - CRISE: {crisis} ===
    Horizon: {horizon} | Date: {datetime.now().strftime('%d/%m/%Y')}
    SCENARIO 1 - ESCALADE CONTROLEE (25%): Montee verbale, rappel ambassadeur, fermeture partielle.
    SCENARIO 2 - STATU QUO TENDU [LE PLUS PROBABLE] (50%): Ni guerre ni paix, negociations en coulisses.
    SCENARIO 3 - DESAMORCAGE (25%): Accord discret, visite officielle, cooperation securitaire.
    INDICATEURS: Declarations officielles, Mouvements militaires, Medias d'Etat, Fermeture frontieres, UE/USA/ONU, Reseaux sociaux Rif/Sahara/Ceuta.
    """

@mcp.tool()
def daily_briefing_med() -> str:
    """Briefing sabah l Med Observatoire"""
    return """
    Pour faire le briefing du jour:
        1. Appelle get_geopolitical_news pour: morocco_spain, morocco_algeria, western_sahara, rif, ceuta_melilla, gibraltar_strait
        2. Appelle get_rss_news pour: el_faro_ceuta, hespress
        3. Fais une synthese: CE QUI S'EST PASSE / POURQUOI C'EST IMPORTANT / CE QUI POURRAIT ARRIVER
        4. Termine par une phrase pour Instagram @medobservatoire, en Darija + Francais, neutre et sourcee.
        5. Donne un score de tension /10 pour chaque dossier.
    """

@mcp.tool()
def tension_score(dossier: str) -> str:
    """Score tawattor 1-10. dossier: morocco_spain, morocco_algeria, western_sahara, rif, ceuta_melilla"""
    return f"""
    Pour calculer le score pour {dossier}:
    1-3: Calme, 4-6: Tension verbale, 7-8: Crise diplomatique, 9-10: Rupture / risque militaire.
    Donne le score + 3 raisons + 1 indicateur a suivre demain.
    """

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
