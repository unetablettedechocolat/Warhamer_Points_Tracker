from django.db import models
from django.contrib.auth.models import AbstractBaseUser


class Acount(AbstractBaseUser):
    idAccount = models.BigAutoField(primary_key=True)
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

            
    idTeam = models.BigAutoField(primary_key=True)
    teamName = models.CharField()
    disposition = models.IntegerField(choices=Disposition)



class Games(models.Model):
    idGame = models.BigAutoField(primary_key=True)
    likedAccoundId = models.ForeignKey(Acount, on_delete=models.CASCADE)
    idTeam1 = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="games_as_team1")
    idTeam2 = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="games_as_team2")


class Missions(models.Model):
    idMission = models.BigAutoField(primary_key=True)
    missionName = models.CharField(max_length=16)
    missionDescription = models.TextField()
    principal = models.BooleanField()


class MissionLinke(models.Model):
    pk = models.CompositePrimaryKey("idMission", "idTeam")
    idMission = models.ForeignKey(Missions, on_delete=models.CASCADE)
    idTeam = models.ForeignKey(Team, on_delete=models.CASCADE)