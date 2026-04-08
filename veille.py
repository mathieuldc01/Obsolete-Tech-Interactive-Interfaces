import requests
import json
import argparse
from bs4 import BeautifulSoup

# ----------------------------
# PARSER CLI
# ----------------------------
parser = argparse.ArgumentParser(description="Veille technologique avec fallback GitHub et scraping site spécifique")
parser.add_argument("--keywords", type=str, nargs="+", default=["IoT", "réemploi technologique"], help="Mots-clés de recherche")
parser.add_argument("--output", type=str, default="veille.json", help="Fichier de sortie JSON")
parser.add_argument("--apikey", type=str, default=None, help="Clé API NewsAPI (facultatif)")
args = parser.parse_args()

keywords = args.keywords
output_file = args.output
api_key = args.apikey

# ----------------------------
# FONCTION NEWSAPI
# ----------------------------
def get_newsapi_articles(keywords, api_key):
    all_articles = []
    for keyword in keywords:
        url = f"https://newsapi.org/v2/everything?q={keyword}&language=fr&pageSize=20&apiKey={api_key}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            for article in data.get("articles", []):
                all_articles.append({
                    "titre": article.get("title"),
                    "auteur": article.get("author"),
                    "url": article.get("url"),
                    "type": "article",
                    "resume": article.get("description")
                })
        else:
            print(f"Erreur NewsAPI pour {keyword}: {response.status_code}")
    return all_articles

# ----------------------------
# FONCTION GITHUB
# ----------------------------
def get_github_projects(keywords):
    all_projects = []
    for keyword in keywords:
        url = f"https://api.github.com/search/repositories?q={keyword}&sort=stars&order=desc"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            for repo in data.get("items", []):
                all_projects.append({
                    "titre": repo.get("name"),
                    "auteur": repo.get("owner", {}).get("login"),
                    "url": repo.get("html_url"),
                    "type": "projet",
                    "resume": repo.get("description")
                })
        else:
            print(f"Erreur GitHub pour {keyword}: {response.status_code}")
    return all_projects

# ----------------------------
# FONCTION SCRAPING LESLIMITESNUMERIQUES.FR
# ----------------------------
def scrape_leslimitesnumeriques(max_articles=5):
    articles = []
    base_url = "https://leslimitesnumeriques.fr/"
    
    try:
        response = requests.get(base_url)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Erreur scraping LesLimitesNumeriques: {e}")
        return articles

    soup = BeautifulSoup(response.text, "html.parser")
    posts = soup.find_all("article")[:max_articles]
    
    for post in posts:
        title_tag = post.find("h2") or post.find("h3")
        titre = title_tag.get_text(strip=True) if title_tag else "Sans titre"
        
        link_tag = post.find("a", href=True)
        url = link_tag['href'] if link_tag else base_url
        
        summary_tag = post.find("p")
        resume = summary_tag.get_text(strip=True) if summary_tag else ""
        
        author_tag = post.find("span", class_="author")
        auteur = author_tag.get_text(strip=True) if author_tag else "Non renseigné"
        
        articles.append({
            "titre": titre,
            "auteur": auteur,
            "url": url,
            "type": "article",
            "resume": resume
        })
    
    return articles

# ----------------------------
# EXECUTION PRINCIPALE
# ----------------------------
if __name__ == "__main__":
    results = []

    # 1️⃣ NewsAPI si clé fournie
    if api_key:
        print("Clé API fournie, récupération via NewsAPI...")
        results = get_newsapi_articles(keywords, api_key)
        if not results:
            print("Aucun résultat NewsAPI, fallback sur GitHub")
            results = get_github_projects(keywords)
    else:
        print("Pas de clé API, récupération via GitHub uniquement")
        results = get_github_projects(keywords)

    # 2️⃣ Ajout des articles du site spécifique
    print("Scraping LesLimitesNumeriques.fr...")
    scraped_articles = scrape_leslimitesnumeriques(max_articles=5)
    results.extend(scraped_articles)

    # 3️⃣ Sauvegarde en JSON
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=4)

    print(f"Veille sauvegardée dans {output_file} ({len(results)} items).")