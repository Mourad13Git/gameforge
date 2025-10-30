def game_universe_prompt(genre: str, ambiance: str, keywords: str, references: str="") -> str:
    """
    Retourne un prompt structuré pour générer l'univers du jeu.
    """
    prompt = f"""
Génère un univers de jeu vidéo :
- Genre : {genre}
- Ambiance : {ambiance}
- Mots-clés : {keywords}
- Inspirations : {references}

Rédige une description immersive, cohérente et concise.
"""
    return prompt

def character_prompt(name: str, role: str, game_genre: str) -> str:
    return f"""
Génère un personnage pour un jeu {game_genre} :
- Nom : {name}
- Rôle : {role}

Donne un background détaillé, des compétences et motivations.
"""
