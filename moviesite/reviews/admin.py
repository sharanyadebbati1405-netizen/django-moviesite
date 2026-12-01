from django.contrib import admin
from .models import Review

admin.site.site_header = "Movie Reviews"
admin.site.site_title = "Movie Reviews"
admin.site.index_title = "Welcome to Movie Reviews Site"

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'rating', 'actor', 'actress', 'review', 'director', 'genre', 'year', 'language')
    list_display_links = ('title','rating','actor','actress','review','director','genre','year','language')
    search_fields = ['title', 'actor', 'actress', 'director', 'genre', 'language']
    list_filter = ('rating', 'year', 'language','director')
    prepopulated_fields = {'slug': ('title',)}