from django.contrib import admin
from .models import Category, MovieVideo, Movie, Actor, Director, Country, Genre, UserProfile

admin.site.register(Category)
admin.site.register(MovieVideo)
admin.site.register(Movie)
admin.site.register(Actor)
admin.site.register(Director)
admin.site.register(Genre)
admin.site.register(Country)
admin.site.register(UserProfile)
