from bdd import *
import random

def add_random_secondary(id_team):
    """Return a secondary mission for the team in parameter that they haven't already and add it to the database"""
    secondary_missions = Missions.objects.filter(principal = False).exclude(MissionLinke__id_team = id_team)
    rand_sec = secondary_missions[random.randint(0, secondary_missions.count())]
    sec = MissionLinke(id_team=id_team, id_mission=rand_sec.id_mission)
    sec.save()

#def primaries_missions(id_game):
    #a voir avec mon pere plus tard
    #dispo_team1 = Team.objects.filter(id_team = Games__id_team1)