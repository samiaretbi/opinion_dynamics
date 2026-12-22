from vi import Agent, Simulation, Config
from pygame.math import Vector2
import random
import csv
import os
import sys

pop_size = "medium"
extremist_level = "severe"
def create_new_csv_filename(pop_size, extremist_level):
    results_folder = os.path.join(
        "results",
        f"{pop_size}_{extremist_level}"
    )

    os.makedirs(results_folder, exist_ok=True)

    run_number = 1

    while True:
        filename = os.path.join(
            results_folder,
            (
                f"population_distribution_{pop_size}_"
                f"{extremist_level}_run_{run_number}.csv"
            )
        )

        if not os.path.exists(filename):
            return filename

        run_number += 1

csv_file_name = create_new_csv_filename(pop_size, extremist_level)

print("Results will be saved to:", csv_file_name)
################ PRESET PARAM #############
distribution_data = []
frame_counter = 0
all_opinion_agents = []
frame = 100
max_frame = 4000

width = 750
height = 750
agent_radius = 8

###################### HELPER FUNCTIONS ##########################
def bounce_on_border(agent):
    next_pos = agent.pos + agent.move
    if next_pos.x <= agent_radius or next_pos.x >= width - agent_radius:
        agent.move.x *= -1
    if next_pos.y <= agent_radius or next_pos.y >= height - agent_radius:
        agent.move.y *= -1


def change_direction_away(agent, other):
    direction = agent.pos - other.pos
    if direction.length() == 0:
        direction = Vector2((random.uniform(-1, 1), random.uniform(-1, 1)))
    direction = direction.normalize()
    speed = agent.move.length()
    if speed == 0:
        speed = 2
    agent.move = direction * speed

population_conditions = {
"small": {
    "right_extremists": 30,
    "left_extremists": 30,
    "neutral": 10
},
"medium": {
    "right_extremists": 60,
    "left_extremists": 60,
    "neutral": 20
},
"large": {
    "right_extremists": 120,
    "left_extremists": 120,
    "neutral": 40
}
}
counts = population_conditions[pop_size]

def inside_neutral_site(agent):
    return (295 <= agent.pos.x <= 445 and 295 <= agent.pos.y <= 445)

##################################################################

############ SITES #################
sites = {
    "left": Vector2(150, 100),
    "right": Vector2(600, 600),
    "neutral": Vector2(370, 370)
}

def choosing_site(agent):
    if agent.is_extremist:
        level = agent.extremist_level

        if level == "medium":
            home_weight = 0.70
            opposite_weight = 0.10
            neutral_weight = 0.20

        elif level == "high":
            home_weight = 0.80
            opposite_weight = 0.05
            neutral_weight = 0.15

        elif level == "severe":
            home_weight = 0.90
            opposite_weight = 0.02
            neutral_weight = 0.08

        if agent.home_site == "left":
            return random.choices(
                ["left", "right", "neutral"],
                weights=[home_weight, opposite_weight, neutral_weight])[0]

        elif agent.home_site == "right":
            return random.choices(
                ["left", "right", "neutral"],
                weights=[opposite_weight, home_weight, neutral_weight])[0]

    elif agent.home_site == "neutral":
        return random.choices(
            ["left", "right", "neutral"],
            weights=[0.20, 0.20, 0.60])[0]
    

    
def move(agent):
    obj = sites[agent.target_site]
    direction = obj - agent.pos
    if direction.length() == 0:
        return
    direction = direction.normalize()
    vel = agent.move.length()
    if vel == 0:
        vel = 2
    agent.move = direction * vel

####################################

############ EXTREMISTS ############

extremists_levels = {
    "medium": {
        "left_opinion": -0.75,
        "right_opinion": 0.75,
        "influence": 0.165
    },
    "high": {
        "left_opinion": -0.90,
        "right_opinion": 0.90,
        "influence": 0.33
    },
    "severe": {
        "left_opinion": -1.0,
        "right_opinion": 1.0,
        "influence": 0.50
    }
}

normal_influence = 0.15
neutral_influence = 0.05


####################################

################### OPINION RELATED #####################

def opinion_category(opinion):
    if opinion <= -0.95:
        return "severe_left"
    elif opinion <= -0.85:
        return "high_left"
    elif opinion <= -0.50:
        return "medium_left"
    elif opinion < 0.50:
        return "neutral"
    elif opinion < 0.85:
        return "medium_right"
    elif opinion < 0.95:
        return "high_right"
    else:
        return "severe_right"

opinion_images = [
    "images/severe_blue.png",      
    "images/high_blue.png",        
    "images/medium_blue.png",      
    "images/white_circle.png",     
    "images/medium_red.png",       
    "images/high_red.png",         
    "images/severe_red.png"  
]

def opnion_and_color(opinion):
    if opinion <= -0.95:
        return 0
    elif opinion <= -0.85:
        return 1
    elif opinion <= -0.50:
        return 2
    elif opinion < 0.50:
        return 3
    elif opinion < 0.85:
        return 4
    elif opinion < 0.95:
        return 5
    else:
        return 6

def opinion_val(value):
    return max(-1.0, min(1.0, value))

def move_towards_opinion(current_opinion, other_opinion, influence):
    new_opinion = current_opinion + influence * (other_opinion - current_opinion)
    return opinion_val(new_opinion)

def update_opinion(agent):
    if agent.cooldown > 0:
        agent.cooldown -= 1
        return
    if inside_neutral_site(agent):
        return
    for i in agent.in_proximity_accuracy():
        other = i[0]
        distance = i[1]
        if other is agent:
            continue
        if hasattr(other, "opinion"):
            if inside_neutral_site(other):
                continue
            if distance > 15:
                continue
            if other.is_extremist:
                influence = other.influence_strength
            else:
                influence = neutral_influence
            agent.opinion = move_towards_opinion(agent.opinion, other.opinion, influence)
            agent.change_image(opnion_and_color(agent.opinion))
            change_direction_away(agent, other)
            agent.cooldown = 5
            break

#########################################################

################ AGENTS SETUP ###############

class DataCollector(Agent):
    def on_spawn(self):
        super().on_spawn()
        self.frame = 0
        self.pos = Vector2((-1000, -1000))
        self.move = Vector2((0, 0))

    def update(self):
        self.pos = Vector2((-10000, -10000))
        self.move = Vector2((0, 0))

        self.frame += 1

        if self.frame % frame != 0:
            return

        counts = {
            "frame": self.frame,

            "severe_left": 0,
            "high_left": 0,
            "medium_left": 0,
            "neutral": 0,
            "medium_right": 0,
            "high_right": 0,
            "severe_right": 0
        }

        for agent in all_opinion_agents:
            category = opinion_category(agent.opinion)
            counts[category] += 1

        distribution_data.append(counts)
        print(counts)

        with open(csv_file_name, "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "frame",
                    "severe_left",
                    "high_left",
                    "medium_left",
                    "neutral",
                    "medium_right",
                    "high_right",
                    "severe_right"
                ]
            )
            writer.writeheader()
            writer.writerows(distribution_data)

        if self.frame >= max_frame:
            print("Simulation finished at frame", self.frame)
            sys.exit()

class ParentAgent(Agent):
    def update(self):
        self.site_timer -= 1
        if self.site_timer <= 0:
            self.target_site = choosing_site(self)
            self.site_timer = random.randint(60, 180)
        move(self)
        bounce_on_border(self)
        super().update()
        update_opinion(self)

class BlueAgent(ParentAgent):
    def on_spawn(self):
        super().on_spawn()
        self.opinion = -0.5
        self.is_extremist = False
        self.home_site = 'left'
        self.cooldown = 0
        self.target_site = self.home_site
        self.site_timer = random.randint(60, 180)
        self.influence_strength = normal_influence
        self.pos = Vector2((random.randint(110, 220), random.randint(40, 150)))
        self.change_image(opnion_and_color(self.opinion))
        all_opinion_agents.append(self)

class RedAgent(ParentAgent):
    def on_spawn(self):
        super().on_spawn()
        self.opinion = 0.5
        self.is_extremist = False
        self.home_site = 'right'
        self.cooldown = 0
        self.influence_strength = normal_influence
        self.target_site = self.home_site
        self.site_timer = random.randint(60, 180)
        self.pos = Vector2((random.randint(560, 670), random.randint(540, 650)))
        self.change_image(opnion_and_color(self.opinion))
        all_opinion_agents.append(self)

class NeutralAgent(ParentAgent):
    def on_spawn(self):
        super().on_spawn()
        self.opinion = 0.0
        self.is_extremist = False
        self.home_site = 'neutral'
        self.cooldown = 0
        self.influence_strength = neutral_influence
        self.target_site = self.home_site
        self.site_timer = random.randint(60, 180)
        self.pos = Vector2((random.randint(330, 440), random.randint(310, 420)))
        self.change_image(opnion_and_color(self.opinion))
        all_opinion_agents.append(self)


class LeftExtremists(BlueAgent):
    def on_spawn(self):
        super().on_spawn()
        self.is_extremist = True
        self.extremist_level = extremist_level
        levels = extremists_levels[self.extremist_level]
        self.opinion = levels["left_opinion"]
        self.influence_strength = levels["influence"]
        self.change_image(opnion_and_color(self.opinion))

class RightExtremists(RedAgent):
    def on_spawn(self):
        super().on_spawn()
        self.is_extremist = True
        self.extremist_level = extremist_level
        levels = extremists_levels[self.extremist_level]
        self.opinion = levels["right_opinion"]
        self.influence_strength = levels["influence"]
        self.change_image(opnion_and_color(self.opinion))

############################################################


##################### RUNNING #############################

(
    Simulation(Config(radius = 100))
    .spawn_site("images/blue_site.png", x = 150, y = 100)
    .spawn_site("images/red_site.png", x = 600, y = 600)
    .spawn_site("images/neutral_site.png", x = 370, y = 370)
    .batch_spawn_agents(counts["right_extremists"], RightExtremists, images = opinion_images)
    .batch_spawn_agents(counts["left_extremists"], LeftExtremists, images = opinion_images)
    .batch_spawn_agents(counts["neutral"], NeutralAgent, images = opinion_images)
    .batch_spawn_agents(1, DataCollector,  images=["images/white_circle.png"])
    .run()
)

############################################################################