from django.contrib import admin

from main.models import *


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'number', 'position','price', 'brithdate','club_id','country_id','created_at')

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name', 'logo','president','coach','found_date','country_id','created_at')

@admin.register(Transfer)
class TransferAdmin(admin.ModelAdmin):
    list_display = ('player_id','old_club','new_club','price','price_tft','season_id')

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('name','created_at')

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name',)