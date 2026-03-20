import shutil
import random
import textwrap

columns = shutil.get_terminal_size().columns
lines = [
    "================================================",
    "Scribe & Steel",
    "A Text-Based RPG",
    "================================================",
    "Where words forge warriors,",
    "and strategy decides victory.",
    "Prepare your champion.",
    "Sharpen your steel.",
    "Write your legend.",
    "\n"

]
for line in lines:
    print(line.center(columns))

input(">> Press enter to begin")

print("What is your name, adventurer?")
while True:
    name = input(">> ").strip()
    if name:
        break

print("Are you a warrior or a mage? ")
while True:
    type = input(">> ").strip()
    type = type.lower()
    if type == "warrior" or type == "mage":
        break

xp_to_level = 20

player = {
    "name": name,
    "type": type,
    "level": 1,
    "gold": 10,
    "xp": 0,
    "xp_to_level": 20,
}

if type == "mage":
    player["max_hp"] = 20
    player["hp"] = 20
    player["moves"] = [
        ("frostbolt", 5, 7),
        ("pyroblast", 6, 10)
    ]
else:
    player["max_hp"] = 30
    player["hp"] = 30
    player["moves"] = [
        ("slash", 4, 6),
        ("stab", 5, 9)
    ]

enemy_templates = [
    {"name": "Venom Viper", "hp": 20, "max_hp": 20, "victory_xp": 10, "moves": [1, 3], "xp": 8, "gold": 5},
    {"name": "Giant Toad", "hp": 30, "max_hp": 30, "victory_xp": 15, "moves": [3, 5], "xp": 14, "gold": 10},
    {"name": "Forest Wolf", "hp": 25, "max_hp": 25, "victory_xp": 10, "moves": [2, 6], "xp": 12, "gold": 8},
    {"name": "Moss Golem", "hp": 30, "max_hp": 30, "victory_xp": 20, "moves": [4, 7], "xp": 25, "gold": 20},
    {"name": "The Guardian", "hp": 30, "max_hp": 30, "victory_xp": 50, "moves": [5, 7], "xp": 25, "gold": 100},
    {"name": "Forest Spirit", "hp": 10, "max_hp": 10, "victory_xp": 10, "moves": [3, 7], "xp": 25, "gold": 10},
    {"name": "Ghostly Spirit", "hp": 10, "max_hp": 10, "victory_xp": 10, "moves": [3, 7], "xp": 25, "gold": 10},
]

forest_intro = [
    {
        "title": "Introduction",
        "description": "You step beneath the ancient canopy of the Whispering Woods forest.\n"
                       "The air is cool and quiet, but something watches from the shadows.\n"
                       "The path ahead splits in two.",
        "choices": ["Take the narrow path deeper into the forest",
                    "Follow the wider trail toward a distant river",
                    "Climb a fallen tree to scout the area"],
        "outcomes": [
            """You follow the tight, winding trail until the trees press so closely together that sunlight barely reaches the ground.""",
            """The forest opens slightly as you follow the broader trail, and the sound of rushing water grows louder.""",
            """You climb the massive fallen trunk, gaining a better view of the forest’s twisting paths."""],
        "xp": [2, 2, 2],
        "enemy": [-1, -1, -1],
        "gold": [2, 2, 2],
        "hp_change": [0, 0, 0],
    },
    {
        "title": "The Forest Guardian",
        "description": textwrap.dedent("""
            A massive shadow moves between the trees. The ground trembles as an
            ancient Forest Guardian steps into view — a towering, bark-covered beast
            with glowing amber eyes. It blocks your path, testing your worth.
        """),
        "choices": [
            "Stand your ground and fight the Guardian",
            "Attempt to communicate with the ancient creature",
            "Retreat quietly and avoid provoking it"
        ],
        "outcomes": [
            "BOSS BATTLE!",
            "The Guardian pauses… then grants you passage with a rumbling growl.",
            "You slip away unnoticed, the forest returning to silence."
        ],
        "xp": [0, 10, 3],
        "enemy": [4, -1, -1],
        "gold": [0, 5, 0],
        "hp_change": [0, 0, 0],
    }

]

# HP decrease
# boolean: viewed
forest_encounters = [
    {
        "title": "The Wolf",
        "description": "A hungry wolf emerges from the underbrush! He circles you, growling.",
        "choices": ["Fight the wolf", "Try to scare the wolf", "Climb a tree and wait"],
        "outcomes": ["Battle!", "The wolf hesitates and eventually leaves.", "You climb safely and watch him pass."],
        "xp": [0, 5, 2],
        "enemy": [2, -1, -1],
        "gold": [0, 2, 2],
        "hp_change": [0, 0, 0],
        "viewed": False,
    },
    {
        "title": "The Chest",
        "description": "You stumble upon a moss-covered chest beneath a fallen log. It looks ancient.",
        "choices": ["Attempt to open it", "Leave it alone", "Check for traps"],
        "outcomes": ["The chest contains gold!", "Nothing ventured, nothing gained.",
                     "You find a trap and disarm it successfully."],
        "xp": [0, 0, 2],
        "enemy": [-1, -1, -1],
        "gold": [5, 0, 0],
        "hp_change": [0, 0, 0],
        "viewed": False,
    },
    {
        "title": "Mushroom Circle",
        "description": textwrap.dedent("""
            You discover a circle of glowing mushrooms in a clearing. 
            The air hums with strange magic. 
            Stepping inside might reveal something... or awaken something.
        """),
        "choices": ["Eat one of the mushrooms", "Step into the circle", "Leave the clearing quickly"],
        "outcomes": ["The mushroom was poisonous!", "A giant toad appears! Battle!", "You avoid poison and a battle."],
        "xp": [0, 0, 0],
        "enemy": [-1, 1, -1],
        "gold": [0, 0, 0],
        "hp_change": [-5, 0, 0],
        "viewed": False,
    },
    {
        "title": "The Fallen Tree",
        "description": textwrap.dedent("""
            A massive oak has collapsed across the trail, its trunk hollow and dark.
            Something glints faintly within... maybe treasure, maybe eyes.
        """),
        "choices": [
            "Peer inside the trunk",
            "Climb over the tree and move on",
            "Set the trunk on fire to flush out anything inside"
        ],
        "outcomes": [
            "A swarm of biting insects bursts out! You take damage.",
            "You pass safely — but find nothing of interest.",
            "A furious forest spirit erupts from the flames! Battle!"
        ],
        "xp": [2, 0, 0],
        "enemy": [-1, -1, 5],
        "gold": [0, 0, 0],
        "hp_change": [-4, 0, 0],
        "viewed": False
    },
    {
        "title": "The Lost Shrine",
        "description": textwrap.dedent("""
            You stumble upon an ancient stone shrine half-shattered by roots.
            Offerings lie scattered, but a faint warmth still lingers.
        """),
        "choices": [
            "Explore the shrine",
            "Meditate quietly",
            "Loot the shrine"
        ],
        "outcomes": [
            "You stumble upon a Venom Viper. Battle!",
            "A gentle light restores your spirit.",
            "A haunting voice curses your greed!"
        ],
        "xp": [0, 4, 0],
        "enemy": [0, -1, -1],
        "gold": [0, 0, 10],
        "hp_change": [0, 10, -6],
        "viewed": False
    },
    {
        "title": "The Broken Blade",
        "description": textwrap.dedent("""
            Gleaming among the roots, a shattered sword hums faintly with old power.
            The air prickles when you touch the fragment.
        """),
        "choices": [
            "Pick up the sword fragment",
            "Leave it alone",
            "Meditate over the weapon"
        ],
        "outcomes": [
            "Power surges through you! But it burns.",
            "Best not to meddle with old relics.",
            "The blade’s glow dims — a spirit thanks you."
        ],
        "xp": [6, 1, 6],
        "enemy": [-1, -1, -1],
        "gold": [0, 0, 0],
        "hp_change": [-4, 0, 2],
        "viewed": False
    },
    {
        "title": "The Whispering Hollow",
        "description": textwrap.dedent("""
            A soft voice calls your name from within a hollow tree.
            The air tastes of sap and sorrow — something wants to be heard.
        """),
        "choices": [
            "Answer the voice",
            "Remain silent",
            "Carve a rune of protection on the bark"
        ],
        "outcomes": [
            "A ghostly figure appears — and demands your life! Battle!",
            "The whispers fade into the wind. You feel oddly peaceful.",
            "The rune glows bright; the whispers turn to a grateful sigh."
        ],
        "xp": [0, 4, 8],
        "enemy": [6, -1, -1],
        "gold": [0, 0, 4],
        "hp_change": [0, 0, 2],
        "viewed": False
    },
    {
        "title": "The Abandoned Camp",
        "description": textwrap.dedent("""
            Torn tents and cold ashes mark where travelers once rested.
            The smell of iron lingers. Something glints under a discarded cloak.
        """),
        "choices": [
            "Search the camp for supplies",
            "Call out to see if anyone is still here",
            "Leave immediately"
        ],
        "outcomes": [
            "You find a few coins... but something bites you from the dark!",
            "A wounded scout crawls out, offering a reward before dying.",
            "You back away quietly."
        ],
        "xp": [4, 6, 0],
        "enemy": [-1, -1, -1],
        "gold": [3, 6, 0],
        "hp_change": [-4, -2, 0],
        "viewed": False
    }
]


def display_stats():
    display_name = f"{player["name"]} the {player["type"].capitalize()}"
    lvl = player["level"]
    gold = player["gold"]
    xp = player["xp"]
    need = player["xp_to_level"] - player["xp"]
    hp = f"{player['hp']}/{player['max_hp']}"
    print("+" + "-" * 30 + "+")
    print(f"| {display_name:<28} |")
    print("|" + " " * 30 + "|")
    print(f"| Level : {lvl:<20} |")
    print(f"| HP    : {hp:<20} |")
    print(f"| Gold  : {gold:<20} |")
    print(f"| XP    : {xp} (need {need})".ljust(31) + "|")
    print("+" + "-" * 30 + "+")
    print()

def hp_choice_change(input):
    player["hp"] += input
    if player["hp"] <= 0:
        return "dead"
    elif player["hp"] >= player["max_hp"]:
        player["hp"] = player["max_hp"]

def battle(enemy_index):
    player_curr_hp = player["hp"]
    enemy_curr_hp = enemy_templates[enemy_index]["hp"]

    print()
    print(f"{name} the {type.capitalize()} vs {enemy_templates[enemy_index]["name"]}")

    while True:

        print(two_bars_side_by_side(player["name"], player_curr_hp, player["max_hp"],
                                    enemy_templates[enemy_index]["name"], enemy_curr_hp,
                                    enemy_templates[enemy_index]["max_hp"]))

        if type == "mage":
            print("What spell will you cast?")
        else:
            print("What move do you choose?")

        print(f"1. {player["moves"][0][0].capitalize()}")
        print(f"2. {player["moves"][1][0].capitalize()}")

        while True:
            choice = input(">> ").strip()
            if choice.isdigit() and int(choice) in (1, 2):
                choice_attack = int(choice)
                break


        attack_hp = random.randint(player["moves"][choice_attack - 1][1], player["moves"][choice_attack - 1][2])
        enemy_curr_hp -= attack_hp
        if enemy_curr_hp <= 0:
            gold_gained = random.randint(1, 10)
            player["gold"] += gold_gained
            print(f"You defeated the {enemy_templates[enemy_index]["name"]}!   +{gold_gained} gold")
            player["hp"] = player_curr_hp
            return 0

        enemy_attack_hp = random.randint(enemy_templates[enemy_index]["moves"][0],
                                         enemy_templates[enemy_index]["moves"][1])
        player_curr_hp -= enemy_attack_hp
        if player_curr_hp <= 0:
            print("You died adventurer.")
            return -1

        print(f"You hit for {attack_hp}! {enemy_templates[enemy_index]["name"]} hit for {enemy_attack_hp}!")
        print()

    # assign dict play hp with hp at the end of the fight


def hp_bar(name, current, max_hp, bar_length=14):
    ratio = current / max_hp
    filled = int(ratio * bar_length)
    bar = "█" * filled + "░" * (bar_length - filled)
    return f"{name}: [{bar}] {current}/{max_hp}"


def two_bars_side_by_side(p_name, p_hp, p_max, e_name, e_hp, e_max):
    left = hp_bar(p_name, p_hp, p_max)
    right = hp_bar(e_name, e_hp, e_max)
    # Pad left side so both lines fit nicely on one line
    spacing = 6
    return left + (" " * spacing) + right


def menu():
    menu_choice = -1

    while True:
        print()
        print("===============MENU===============")
        print("1. Venture deeper into the forest")
        print("2. View status")
        print("3. Rest (restore HP for a fee)")
        print("4. Quit game")

        while True:
            choice = input(">> ").strip()
            if choice.isdigit() and int(choice) in (1, 2, 3, 4):
                menu_choice = int(choice)
                break

        match menu_choice:
            case 1:
                return 'y'
            case 2:
                display_stats()
                menu_choice = -1
            case 3:
                print()
                rest()
                print()
                menu_choice = -1
            case 4:
                return 'q'


def rest():
    if player["gold"] < 2:
        print("Not enough gold!")

    rest_choice = -1
    print("Would you like to spend 2 gold and regain 10 HP?")
    print("1. Yes")
    print("2. No")

    while True:
        choice = input(">> ").strip()
        if choice.isdigit() and int(choice) in (1, 2):
            rest_choice = int(choice)
            break

    match rest_choice:
        case 1:
            player["gold"] -= 2
            player["hp"] += 10
            if player["hp"] > player["max_hp"]:
                player["hp"] = player["max_hp"]
                print(f"Your HP is now full!")
                return
            print(f"Your HP is now {player["hp"]}!")
            return
        case 2:
            return

def print_encounter(index, is_intro_end):
    if is_intro_end:
        encounter = forest_intro[index]
    else:
        encounter = forest_encounters[index]

    # display flavor text
    print(encounter["description"])
    for i, choice in enumerate(encounter["choices"], 1):
        print(f"{i}. {choice}")

    # --- input validation
    while True:
        choice = input(">> ").strip()
        if choice.isdigit() and int(choice) in (1, 2, 3):
            encounter_choice = int(choice)
            break
        print("Please enter 1, 2, or 3.")

    idx = encounter_choice - 1
    print(encounter["outcomes"][idx], end="")

    # --- HP changes
    hp_delta = encounter["hp_change"][idx]
    if hp_delta != 0:
        sign = "+" if hp_delta > 0 else ""
        print(f"  {sign}{hp_delta} HP", end="")
        result = hp_choice_change(hp_delta)
        # result could be "dead"
        if result == "dead":
            return "dead"

    # --- XP
    if encounter["xp"][idx] > 0:
        print(f"  +{encounter['xp'][idx]} XP", end="")
        level_up(encounter["xp"][idx])

    # --- Gold
    if encounter["gold"][idx] > 0:
        print(f"  +{encounter['gold'][idx]} gold")
        player["gold"] += encounter["gold"][idx]

    # --- always return something predictable:
    enemy_index = encounter["enemy"][idx]
    if enemy_index >= 0:
        return enemy_index  # battle number
    else:
        return None          # no fight happening


# def print_encounter(index, is_intro_end):
#     if is_intro_end:
#         encounter = forest_intro[index]
#     else:
#         encounter = forest_encounters[index]
#
#     encounter_choice = -1
#
#     print(encounter["description"])
#     print(f"1. {encounter["choices"][0]}")
#     print(f"2. {encounter["choices"][1]}")
#     print(f"3. {encounter["choices"][2]}")
#
#     while True:
#         choice = input(">> ").strip()
#         if choice.isdigit() and int(choice) in (1, 2, 3):
#             encounter_choice = int(choice)
#             break
#
#     idx = encounter_choice - 1
#
#     print(encounter["outcomes"][idx], end="")
#
#     if encounter["hp_change"][idx] < 0:
#         print(f"  {encounter['hp_change'][idx]} HP", end="")
#         return hp_choice_change(encounter['hp_change'][idx])
#     if encounter["hp_change"][idx] > 0:
#         print(f"  +{encounter['hp_change'][idx]} HP", end="")
#         hp_choice_change(encounter['hp_change'][idx])
#     if encounter["xp"][idx] > 0:
#         print(f"  +{encounter['xp'][idx]} XP", end="")
#         level_up(encounter["xp"][idx])
#
#     if encounter["gold"][idx] > 0:
#         print(f"  +{encounter['gold'][idx]} gold")
#         player["gold"] += encounter["gold"][idx]
#
#     return encounter["enemy"][idx]


def level_up(xp_inc):
    player["xp"] += xp_inc

    if player["xp"] >= player["xp_to_level"]:
        player["level"] += 1
        player["xp"] -= player["xp_to_level"]
        player["xp_to_level"] += 5


def main():
    display_stats()

    print_encounter(0, True)

    num_encounters = 0

    while num_encounters < 3:
        if menu() == 'q':
            print("Game over.")
            return
        index_enc = random.randint(0, len(forest_encounters) - 1)
        print()
        fight = print_encounter(index_enc, False)
        if fight == "dead":
            print("\nYou died adventurer.")
            return
        if isinstance(fight, int) and fight >= 0:
            if battle(fight) < 0:
                return
            else:
                continue
        num_encounters += 1

    print()
    print()
    if menu() == 'q':
        print("Game over.")
        return

    print()
    fight_boss = print_encounter(1, True)
    if isinstance(fight_boss, int) and fight_boss >= 0:
        if battle(fight_boss) == 0:
            print()
            display_stats()
            print("Nicely played! Game Over!")
        else:
            print()
            display_stats()
            print("Game Over!")
    else:
        print()
        display_stats()
        print("Game Over!")



main()


def strange_sounds():
    print("A distant howl echoes through the trees.")
    print("Branches snap somewhere behind you.")
    print("You are not alone.")
    print("What will you do?")
    print("1. Investigate the sound")
    print("2. Hide and wait")
    print("3. Prepare your weapon")
    while True:
        choice = input(">> ")
        if choice == "1" or choice == "2" or choice == "3":
            break
        else:
            print("Invalid choice, try again.")

    return int(choice)


def mushroom_circle():
    print("You discover a circle of glowing mushrooms in a clearing.")
    print("The air hums with strange magic.")
    print("Stepping inside might reveal something... or awaken something.")
    print("What will you do?")
    print("1. Step into the circle")
    print("2. Examine the mushrooms")
    print("3. Leave the clearing quietly")
    #eat
    while True:
        choice = input(">> ")
        if choice == "1" or choice == "2" or choice == "3":
            break
        else:
            print("Invalid choice, try again.")

    return int(choice)
