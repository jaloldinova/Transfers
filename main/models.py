from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Season(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField()
    def __str__(self):
        return self.name

class Club(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField()
    president = models.CharField(max_length=100)
    coach = models.CharField(max_length=100)
    found_date = models.DateTimeField()
    country_id = models.ForeignKey(Country, on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    def __str__(self):
        return self.name

class Player(models.Model):
    name = models.CharField(max_length=100)
    number = models.IntegerField()
    position = models.CharField(max_length=100)
    price = models.IntegerField()
    brithdate = models.DateField()
    club_id = models.ForeignKey(Club, on_delete=models.CASCADE)
    country_id = models.ForeignKey(Country, on_delete=models.CASCADE)
    created_at = models.DateField()
    def __str__(self):
        return self.name

class Transfer(models.Model):
    player_id = models.ForeignKey(Player, on_delete=models.CASCADE)
    old_club= models.ForeignKey(Club, on_delete=models.CASCADE, related_name='old_club')
    new_club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='new_club')
    price = models.IntegerField()
    price_tft=models.IntegerField()
    season_id = models.ForeignKey(Season, on_delete=models.CASCADE)
    def __str__(self):
        return self.old_club.name
