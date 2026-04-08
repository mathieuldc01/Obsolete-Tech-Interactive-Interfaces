# Projet de Veille Technologique

**Élève : Londiche Mathieu**

---

## Titre du projet

**Réemploi créatif de technologies obsolètes pour des interfaces interactives**

---

## Présentation du projet

Dans un contexte où les technologies évoluent à un rythme effréné, une grande partie du matériel électronique devient rapidement obsolète. Pourtant, ces objets dépassés possèdent encore un potentiel créatif considérable. Ce projet explore le **réemploi créatif de technologies obsolètes**, afin de concevoir de nouvelles formes d’interaction mêlant **design, détournement et innovation**.

Réalisé dans le cadre du cours de veille technologique, ce travail vise à comprendre comment des dispositifs anciens peuvent être transformés en interfaces interactives originales. L’objectif est à la fois **d’observer les tendances actuelles** et **d’expérimenter des pistes concrètes de réutilisation**.

---

## Livrables du projet

Le projet s’articule autour de trois principaux livrables :

1. **Présentation synthétique du sujet et de ses enjeux**  
   Une introduction claire pour situer le contexte et l’intérêt du réemploi créatif.

2. **Méthodologie de veille**  
   Description détaillée des outils, sources et stratégies utilisées pour collecter et analyser l’information.

3. **Veille technologique complète**  
   Une synthèse des tendances, projets, initiatives et perspectives concernant le réemploi créatif des technologies obsolètes.

---

## Exemple de commande Python pour automatiser la veille

Le projet inclut un **script Python (`veille.py`)** permettant d’automatiser la collecte d’informations sur le réemploi technologique. L’objectif est de faciliter la veille en récupérant rapidement des sources pertinentes (articles, projets GitHub, actualités) correspondant à des mots-clés définis.  

### Fonctionnalité principale
- Interroge des API de recherche ou de bases de données pour trouver des contenus récents.
- Filtre les résultats en fonction des mots-clés spécifiés.
- Exporte automatiquement les données collectées dans un fichier JSON (`veille.json`) pour une exploitation ultérieure (analyse, tri, synthèse).

### Exemple de commande

```bash
python veille.py --keywords IoT "réemploi technologique" --apikey VOTRE_CLE_API --output veille.json