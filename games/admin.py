from django.contrib import admin
from .models import Game, Character, Favorite, APIUsage

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'genre', 'created_at')  # user = auteur réel
    list_filter = ('genre', 'created_at')
    search_fields = ('title', 'user__username', 'keywords')
    # prepopulated_fields = {"slug": ("title",)}  # supprime car pas de champ slug
    readonly_fields = ('created_at',)


@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ('name', 'game', 'role', 'health', 'created_at')
    search_fields = ('name', 'game__title', 'role')

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'game', 'created_at')
    search_fields = ('user__username', 'game__title')

@admin.register(APIUsage)
class APIUsageAdmin(admin.ModelAdmin):
    list_display = ('user', 'calls_count', 'lifetime_calls', 'period_started_at')
    search_fields = ('user__username',)
