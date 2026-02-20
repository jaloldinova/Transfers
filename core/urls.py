from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),
    path('clubs/',ClubsView.as_view(), name='clubs'),

    path('clubs/<int:pk>/', ClubView.as_view(), name='country-club'),
    path('latest-transfers/',LatestTransfersView.as_view(), name='latest-transfers'),
    path('players/',PlayersView.as_view(), name='players'),
    path('u20-players/', PlayersView.as_view(), name='u20_players'),
    path('about/', AboutView.as_view(), name='about'),
    path('tryouts/', TryoutsView.as_view(), name='tryouts'),
    path('stats/', StatsView.as_view(), name='stats'),
    path('country-clubs/', CountryClubsView.as_view(), name='country-clubs'),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
