from django.db import models
from django.contrib.auth.models import AbstractBaseUser


class Acount(AbstractBaseUser):
    id_account = models.BigAutoField(primary_key=True)
    identifier = models.EmailField(unique=True)
    #Pas besoin de mettre de champs password, c'est déja géré
    REQUIRED_FIELDS = ["identifier"]


class Team(models.Model):
    class Disposition(models.IntegerChoices):
            TAKE_AND_HOLD = 0
            DISRUPTION = 1
            PURGE_THE_FOE = 2
            PRIORITY_ASSETS = 3
            RECONNAISSANCE = 4

    
    id_team = models.BigAutoField(primary_key=True)
    team_name = models.CharField()
    disposition = models.IntegerField(choices=Disposition)

#SELECT disposition FROM Team JOIN Games ON Team.id_team = Games.id_team1 WHERE Games.id_game = ...;

class Games(models.Model):
    id_game = models.BigAutoField(primary_key=True)
    liked_accound_id = models.ForeignKey(Acount, on_delete=models.CASCADE)
    team1 = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="games_as_team1")
    team2 = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="games_as_team2")


class Missions(models.Model):
    id_mission = models.BigAutoField(primary_key=True)
    mission_name = models.CharField(max_length=16)
    mission_description = models.TextField()
    principal = models.BooleanField()


class MissionLink(models.Model):
    pk = models.CompositePrimaryKey("id_mission", "id_team")
    mission = models.ForeignKey(Missions, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)