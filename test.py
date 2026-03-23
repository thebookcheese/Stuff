
import faker
import random

fake = faker.Faker()

countries = {
    "Germany" : "de_DE",
    "Denmark" : "dk_DK",
    "Spain" : "es_ES",
    "England" : "en_GB"
}

def Generate_Team_Name():
    Words = random.randint(2, 3)
    if Words == 2:
        fake = faker.Faker()
        return fake.city() + " FC"
    else:
        fake = faker.Faker()
        return fake.city() + " " + random.choice(["City", "United"]) +  " FC"

def Generate_Player_Name(nationality):
    code = countries[nationality]
    fake = faker.Faker(code)
    return fake.name_male()

def Generate_Attributes():
    Attack = random.randint(0, 99)
    Defense = random.randint(0, 99)
    return {"Attack" : Attack, "Defense": Defense}


class Player:
    def __init__(self, nationality):
        self.nationality = nationality
        self.age = None
        self.name = Generate_Player_Name(self.nationality)

        self.Attributes = Generate_Attributes()

class Team:
    def __init__(self, Players:list):
        self.Players = {}
        self.TotalPlayers = len(Players)
        self.AvgTeamAttack = 0
        self.AvgTeamDefense = 0
        for i in Players:
            self.Players[i.name] = i
            self.AvgTeamAttack += i.Attributes["Attack"]
            self.AvgTeamAttack += i.Attributes["Defense"]
        
        self.AvgTeamAttack = self.AvgTeamAttack / self.TotalPlayers
        self.AvgTeamDefense = self.AvgTeamDefense / self.TotalPlayers
        
