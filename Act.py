class Robot:
    def __init__(self, name, model, purpose):
        self.name = name
        self.model = model
        self.purpose = purpose

    def introduce(self):
        print("🤖 Robot Introduction")
        print("Name:", self.name)
        print("Model:", self.model)
        print("Purpose:", self.purpose)


# Creating object
my_robot = Robot("RoboMax", "RX-101", "Helping humans")

# Calling method
my_robot.introduce()
