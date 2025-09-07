from django.contrib import admin
from hunt.models import Place, PlacePhoto, Vote

class PlacePhotoInline(admin.TabularInline):
    model = PlacePhoto
    extra = 1

@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ("name","category","district","municipality","ward","good_count","bad_count")
    list_filter = ("category","district","municipality")
    search_fields = ("name","description","locality","nearby_landmark","famous_for")
    inlines = [PlacePhotoInline]

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ("place","session_id","choice","created_at")
    list_filter = ("choice",)
