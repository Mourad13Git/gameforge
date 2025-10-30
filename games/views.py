
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Game
from .ai_utils import generate_text, generate_image  # si tu as déjà ai_utils.py
import os


@login_required
def create_game(request):
    """Vue pour générer un nouveau jeu à partir d’un prompt utilisateur."""
    if request.method == "POST":
        prompt = request.POST.get("prompt")
        genre = request.POST.get("genre", "Fantasy")
        ambiance = request.POST.get("ambiance", "Dark")

        # Génération du texte via l’IA
        story = generate_text(f"Create a story for a {genre} game in a {ambiance} ambiance: {prompt}")

        # Génération d'une image pour le jeu
        image_path = f"media/games/{request.user.username}_{genre}.png"
        os.makedirs(os.path.dirname(image_path), exist_ok=True)
        generate_image(f"{genre} game, {ambiance} atmosphere", output_path=image_path)

        # Enregistrement du jeu dans la base
        game = Game.objects.create(
            user=request.user,
            title=prompt,
            story=story,
            genre=genre,
            ambiance=ambiance,
            image=image_path
        )
        return redirect("game_detail", game_id=game.id)

    return render(request, "games/create_game.html")


@login_required
def dashboard(request):
    games = Game.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'games/dashboard.html', {'games': games})

# Create your views here.
@login_required
def game_detail(request, game_id):
    game = Game.objects.get(id=game_id)
    return render(request, 'games/game_detail.html', {'game': game})
