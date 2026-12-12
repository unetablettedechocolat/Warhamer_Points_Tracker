from backend.warhammer.models import *
import random

def add_random_secondary(id_team):
    """Return a secondary mission for the team in parameter that they haven't already and add it to the database"""
    secondary_missions = Missions.objects.filter(principal = False).exclude(MissionLinke__team = id_team)
    rand_sec = secondary_missions[random.randint(0, secondary_missions.count())]
    sec = MissionLink(team=id_team, mission=rand_sec.mission)
    sec.save()

def add_primary_mission(id_team, id_mission):
    prim = MissionLink(team=id_team, mission = id_mission)
    prim.save()

def get_primary_missions(dispoJ1,dispoJ2):
    """
        TAKE_AND_HOLD = 0
        DISRUPTION = 1
        PURGE_THE_FOE = 2
        PRIORITY_ASSETS = 3
        RECONNAISSANCE = 4
    """
    missions_list = [["Battlefield Dominance", "Determined Acquisition", "Immovable Object", "Inescapable Dominion", "Purge And Secure"],
                     ["Death Trap", "Outmanoeuvre","Delaying Action", "Locate And Deny", "Smoke And Mirrors"],
                     ["Unstoppable Force","Punishment", "Meatgrinder", "Destroyer's Wrath", "Consecrate"],
                     ["Secure Asset", "Extract Relic", "Vital Link", "Sabotage", "Vanguard Operation"],
                     ["Reconnaissance Sweep", "Surveil The Foe", "Triangulation", "Search And Scour", "Gather Intel"]]

    return (missions_list[dispoJ1][dispoJ2], missions_list[dispoJ2][dispoJ1])