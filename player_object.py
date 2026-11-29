class Ship:
    def __init__(self, Class, Skills):
        self.Class = Class
        self.Skills = Skills

    def ReturnSkills(self):
        return self.Skills


class Destroyer(Ship):
    def __init__(self):
        super().__init__(

            # Class
            "Destroyer",

            # Skills
            ["Heavy engine boost"])

    
class Cruiser(Ship):
    def __init__(self):
        super().__init__(

            # Class
            "Cruiser",

            # Skills
            ["Engine boost", "Smoke generator"])