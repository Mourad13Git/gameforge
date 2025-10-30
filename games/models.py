

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Game(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="games")
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    ambiance = models.CharField(max_length=100)
    keywords = models.TextField(blank=True)
    story = models.TextField()
    image = models.ImageField(upload_to='games/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user.username})"
# ------------------------------
# Helpers pour upload path
# ------------------------------
def game_image_upload_path(instance, filename):
    # Ex: media/games/game_3/cover_filename.png
    return f'games/game_{instance.id or "tmp"}/{filename}'

def character_image_upload_path(instance, filename):
    # Ex: media/games/game_3/characters/charname_filename.png
    game_id = instance.game.id if instance.game else "nogame"
    safe_name = instance.name.replace(' ', '_') if instance.name else 'character'
    return f'games/game_{game_id}/characters/{safe_name}_{filename}'

# ------------------------------
# Game
# ------------------------------


    # Métadonnées
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)  # on pourra remplir automatiquement plus tard
    genre = models.CharField(max_length=100, blank=True)
    ambiance = models.CharField(max_length=120, blank=True)
    keywords = models.CharField(max_length=300, blank=True, help_text="Mots-clés séparés par des virgules")

    # Contenu généré
    pitch = models.TextField(blank=True, help_text="Fiche de présentation / pitch")
    lore = models.TextField(blank=True, help_text="Univers / description globale")
    scenario = models.TextField(blank=True, help_text="Scénario structuré (trois actes, etc.)")

    # Liens vers images (ImageField pour stockage local)
    cover_image = models.ImageField(upload_to=game_image_upload_path, null=True, blank=True)

    # Relations
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='games')

    # Paramètres
    visibility = models.CharField(max_length=10, choices=VISIBILITY_CHOICES, default='private')
    is_featured = models.BooleanField(default=False)

    # Métriques / audits
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['author']),
            models.Index(fields=['slug']),
            models.Index(fields=['visibility']),
        ]

    def __str__(self):
        return f"{self.title} ({self.author.username})"


# ------------------------------
# Character
# ------------------------------
class Character(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='characters')
    name = models.CharField(max_length=140)
    role = models.CharField(max_length=120, blank=True, help_text="Classe / rôle narratif")
    gameplay_notes = models.TextField(blank=True, help_text="Compétences, capacités, mécaniques de jeu")
    background = models.TextField(blank=True)
    image = models.ImageField(upload_to=character_image_upload_path, null=True, blank=True)
    # Optionnel : champs de gameplay simples
    health = models.IntegerField(default=100)
    mana = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ('game', 'name')

    def __str__(self):
        return f"{self.name} — {self.game.title}"


# ------------------------------
# Favorite (User favoris)
# ------------------------------
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'game')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} favoris -> {self.game.title}"


# ------------------------------
# APIUsage (limitation et audit des appels IA)
# ------------------------------
class APIUsage(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='api_usage')
    # compteur d'appels restants pour la période
    calls_count = models.IntegerField(default=0)
    # timestamp du dernier reset de période (par ex. quotidien)
    period_started_at = models.DateTimeField(default=timezone.now)
    # optionnel : total lifetime calls
    lifetime_calls = models.BigIntegerField(default=0)

    def increment(self, n=1):
        self.calls_count += n
        self.lifetime_calls += n
        self.save(update_fields=['calls_count', 'lifetime_calls'])

    def reset_period(self):
        self.calls_count = 0
        self.period_started_at = timezone.now()
        self.save(update_fields=['calls_count', 'period_started_at'])

    def __str__(self):
        return f"APIUsage {self.user.username} calls={self.calls_count}"
