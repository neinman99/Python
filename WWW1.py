import random
from dataclasses import dataclass


ROUTES = ("left", "right", "up", "down", "straight")
ROUTE_NUMBERS = {
    "1": "left",
    "2": "right",
    "3": "up",
    "4": "down",
    "5": "straight",
}
ROUTE_MESSAGES = {
    "left": (
        "You enter the ghost market, where unseen merchants whisper behind veils.",
        "You follow a narrow bone road beneath banners woven from shadow.",
        "A trail of lost souls leads you deeper into the leftmost caverns.",
    ),
    "right": (
        "You cross the Styx as something enormous stirs in the black water.",
        "You pass silent tomb cottages marked with forgotten names.",
        "A distant funeral bell rings as the road descends into the ashlands.",
    ),
    "up": (
        "You climb toward the embering cliffs beneath a sky that never brightens.",
        "The path rises past a shrine where shades leave offerings of memory.",
        "You follow the infernal mountain road as cindered ravens circle overhead.",
    ),
    "down": (
        "You descend into a silent valley drowned in sulfurous mist.",
        "You pass beneath petrified trees whose roots clasp shattered graves.",
        "A cold underwind carries the distant cries of the damned.",
    ),
    "straight": (
        "You wander through the crossroads of souls, each shade carrying a confession.",
        "The road stretches ahead through fields of ash and broken milestones.",
        "You press onward beneath a vast gate crowned with ancient chains.",
    ),
}
ROUTE_MESSAGE_RANDOM = random.Random()
OUTCOMES = ("event", "shop", "chest", "cache", "healer", "challenge")
OUTCOME_WEIGHTS = (6, 6, 14, 6, 4, 4)
KEY_LIMIT = 15
FINAL_BOSS_DEPTH = 250
FINAL_BOSS_HEALTH = 1000
TROLL_QUEST_DEPTH = 20
TROLLS_TO_DEFEAT = 5
TROLL_HEALTH = 14
GOOD_ENDING_GOLD = 50
CHAMPION_HEALTH = 18
SPECIAL_ATTACK_COST = 3
PARTY_RECRUITMENT_DEPTHS = (10, 30, 50)
PERSONALITIES = (
    ("Brave", "deals 2 extra damage"),
    ("Cautious", "reduces enemy attacks by 1"),
    ("Witty", "sometimes deals 3 bonus damage"),
    ("Compassionate", "restores 1 spirit when they attack"),
    ("Loyal", "deals 1 extra damage"),
)
KIDNAPPING_CHANCE = 0.001  
GOD_MEETING_CHANCE = 0.05
GLAIVE_DROP_CHANCE = 0.05
CAVE_EVENT_CHANCE = 0.00001
CAVE_FIGHTS_FOR_SPELLBOOK = 3
CAVE_ESCAPE_ROUNDS = 5
CAVE_KIDNAPPING_CHANCE = 0.75
BATTLE_WIN_CHEAT = "persona3portable"
ESCAPE_ROUNDS = 5
ESCAPE_CHOICES = (
    "pick the cell lock",
    "distract the guard",
    "climb through the grate",
    "crawl through the drain",
)
CAVE_ESCAPE_CHOICES = (
    "follow the cold draft",
    "squeeze through the narrow crack",
    "climb toward the pale glow",
    "cross the ledge above the chasm",
)
STORY_DIALOGUE = (
    (
        "Apis: I never thought I would see you again.",
        "{name}: I have missed you since you died.",
    ),
    (
        "Apis: It has been years, but I still remember our last day together.",
        "{name}: I carried that memory with me until my own end.",
    ),
    (
        "Apis: The Underworld is a strange place for a reunion.",
        "{name}: I am just glad I found you here.",
    ),
    (
        "Apis: Do you remember promising we would find each other again?",
        "{name}: I thought it was only something people said.",
    ),
    (
        "Apis: There is something about this place I have not told you.",
        "{name}: I can tell you are holding something back.",
    ),
)
PLAYER_STORY_DIALOGUE = {
    "female": (
        "I missed you, Apis. I had a thousand questions, but seeing you comes first.",
        "I carried that memory with me. It turns out I am very good at holding "
        "onto things and very bad at letting go.",
        "It is a strange place for a reunion, but you have always had dramatic "
        "timing.",
        "I remember. I just did not expect the universe to take our promise so "
        "literally.",
        "I knew you were hiding something. You have the least subtle guilty "
        "expression in either realm.",
    ),
    "male": (
        "Apis, I missed you. I had a speech prepared, but apparently left it in "
        "the mortal world.",
        "I carried that memory to the end. It turns out memories are harder to "
        "lose than my sense of direction.",
        "I thought the afterlife would be less surprising. I was spectacularly "
        "wrong.",
        "I remember. I was hoping we'd meet somewhere with better weather.",
        "You can tell me now. We have already crossed death; awkward talks "
        "should be easy.",
    ),
    "other": (
        "Apis, I missed you. I had a plan for what to say, and it has completely "
        "deserted me.",
        "I kept that memory close. Some things outlast even the person carrying "
        "them.",
        "Strange place for a reunion. Typical of us to make an entrance.",
        "I remember. Turns out promises can be pretty stubborn.",
        "I knew it. You have the face of someone carrying a very dramatic secret.",
    ),
}
ITEMS = (
    ("Healing Draught", "restore up to 8 spirit", 7, "heal", 8),
    ("Warding Incense", "reduce negative events to 15% for 3 routes", 8, "ward", 3),
    ("Stoneblood Potion", "gain 2 defense for 3 routes", 10, "defense", 3),
    ("Fortune Tonic", "gain 50% more coins for 3 routes", 10, "fortune", 3),
)
WEAPONS = {
    "common": (
        ("Bone Dagger", 1, 3, 6),
        ("Charred Club", 1, 3, 6),
        ("Ashen Shiv", 1, 3, 6),
        ("Gravewood Cudgel", 1, 3, 6),
        ("Mourner's Knife", 1, 3, 6),
        ("Hollowfang Dirk", 1, 3, 6),
        ("Rustbound Sickle", 1, 3, 6),
    ),
    "uncommon": (
        ("Wraithblade", 3, 7, 12),
        ("Soulreaver Axe", 3, 7, 12),
        ("Phantom Glaive", 3, 7, 12),
        ("Gravekeeper's Mace", 3, 7, 12),
        ("Banshee's Edge", 3, 7, 12),
        ("Ashwalker Flail", 3, 7, 12),
        ("Ferryguard Cutlass", 3, 7, 12),
    ),
    "rare": (
        ("Cerberus Fang", 5, 14, 25),
        ("Acheron Spear", 5, 14, 25),
        ("Stygian Halberd", 5, 14, 25),
        ("Soulfire Saber", 5, 14, 25),
        ("Oblivion Scythe", 5, 14, 25),
        ("Nightmare Maul", 5, 14, 25),
        ("Erebus Longbow", 5, 14, 25),
    ),
    "legendary": (
        ("Nyx' Wristdaggers", 8, 30, 50),
        ("Underworld Crownblade", 8, 30, 50),
        ("Hades' Judgment", 8, 30, 50),
        ("Eternal Nightfall", 8, 30, 50),
        ("Thanatos' Reaper", 8, 30, 50),
        ("Sword of Ferrum", 8, 30, 50),
        ("Abyssal Worldbreaker", 8, 30, 50),
    ),
}
RARITY_WEIGHTS = (55, 27, 13, 5)


@dataclass(frozen=True)
class Weapon:
    name: str
    rarity: str
    defense: int
    sale_price: int
    buy_price: int


@dataclass
class PartyMember:
    name: str
    gender: str
    pronouns: str
    personality: str
    weapon: Weapon


MYTHIC_WEAPON = Weapon("Book of Whiro", "mythic", 20, 100, 100)
MYTHIC_SPELLBOOK_KOHAH = Weapon(
    "Mythic Spellbook of Ko'ha'h", "mythic", 24, 150, 150
)


@dataclass(frozen=True)
class Consumable:
    name: str
    description: str
    buy_price: int
    effect: str
    strength: int


CONSUMABLES = tuple(
    Consumable(name, description, price, effect, strength)
    for name, description, price, effect, strength in ITEMS
)
GODLY_CONSUMABLE = Consumable(
    "Ambrosia of the Underworld",
    "damage an enemy for 75% of its spirit, restore your spirit, and double "
    "your damage for the rest of battle",
    0,
    "battle_essence",
    0,
)
ALL_CONSUMABLES = CONSUMABLES + (GODLY_CONSUMABLE,)
GLAIVE_OF_THE_CONDUITS = Weapon(
    "Glaive of the Conduits", "mythic", 12, 100, 100
)


def draw_weapon():
    rarity = random.choices(tuple(WEAPONS), weights=RARITY_WEIGHTS, k=1)[0]
    name, defense, sale_price, buy_price = random.choice(WEAPONS[rarity])
    return Weapon(name, rarity, defense, sale_price, buy_price)


class JourneyStory:
    def __init__(self):
        self.enabled = False
        self.player_name = "Traveler"
        self.gender = "unspecified"
        self.pronouns = "they/them"

    def choose(self):
        while True:
            choice = input("Play with story? (yes/no): ").strip().lower()
            if choice in ("yes", "y"):
                self.enabled = True
                break
            if choice in ("no", "n"):
                return
            print("Choose yes or no.")

        self.player_name = input(
            "Choose your character's name (blank for Traveler): "
        ).strip() or "Traveler"
        self.gender = input(
            "Choose your character's gender (blank for unspecified): "
        ).strip() or "unspecified"
        self.pronouns = input(
            "Choose your character's pronouns (blank for they/them): "
        ).strip() or "they/them"
        print(
            f"You are {self.player_name}, {self.gender}, "
            f"using {self.pronouns} pronouns."
        )
        print(
            "Years ago, your best friend Apis died. After your own death, "
            "you awaken in the Underworld and finally find Apis again."
        )

    def show_dialogue(self, depth):
        if not self.enabled:
            return
        if depth == FINAL_BOSS_DEPTH:
            gender = self.gender.strip().casefold()
            if gender == "female":
                question = (
                    "Apis, that's not your real name, is it? You have always "
                    "been terrible at keeping secrets."
                )
            elif gender == "male":
                question = (
                    "Apis, why Apophis? Please tell me it is not because you "
                    "eat the furniture."
                )
            else:
                question = (
                    "Apis, why do they call you Apophis? I am prepared for the "
                    "answer to be weird."
                )
            print(f"\n{self.player_name}: {question}")
            print(
                "Apis: Apis was the name I used with you. My true name is "
                "Apophis, Lord of Chaos."
            )
            return

        dialogue_index = (depth // 5 - 1) % len(STORY_DIALOGUE)
        gender = self.gender.strip().casefold()
        player_lines = PLAYER_STORY_DIALOGUE.get(gender, PLAYER_STORY_DIALOGUE["other"])
        apis_line = STORY_DIALOGUE[dialogue_index][0]
        print(f"\n{apis_line}")
        print(f"\n{self.player_name}: {player_lines[dialogue_index]}")


class KingdomGame:
    def __init__(self):
        self.health = 20
        self.infinite_health = False
        self.gold = 12
        self.keys = 3
        self.keys_issued = 3
        self.keys_used = 0
        self.weapons = []
        self.items = {}
        self.routes_taken = 0
        self.warding_ends_at = -1
        self.defense_ends_at = -1
        self.fortune_ends_at = -1
        self.force_kidnap_next_route = False
        self.force_cave_event_next_route = False
        self.force_god_quest_next_route = False
        self.cave_guardians_defeated = 0
        self.worst_ending = False
        self.final_boss_defeated = False
        self.story = JourneyStory()
        self.troll_quest_offered = False
        self.troll_quest_active = False
        self.troll_gem_obtained = False
        self.troll_quest_completed = False
        self.god_quest_offered = False
        self.god_quest_active = False
        self.god_quest_completed = False
        self.god_quest_giver = None
        self.god_knight_quest_active = False
        self.god_knight_champion_defeated = False
        self.god_knight_quest_completed = False
        self.high_rank_knight = False
        self.party = []
        self.next_recruitment_depth = PARTY_RECRUITMENT_DEPTHS[0]

    def take_damage(self, damage):
        if self.infinite_health:
            return
        self.health -= damage

    def carried_weapons(self):
        return self.weapons + [member.weapon for member in self.party]

    def has_weapon(self, name):
        return any(weapon.name == name for weapon in self.carried_weapons())

    def grant_all_weapons(self):
        existing_names = {weapon.name for weapon in self.carried_weapons()}
        for rarity, weapons in WEAPONS.items():
            for name, defense, sale_price, buy_price in weapons:
                if name not in existing_names:
                    self.weapons.append(
                        Weapon(name, rarity, defense, sale_price, buy_price)
                    )
                    existing_names.add(name)
        if MYTHIC_WEAPON.name not in existing_names:
            self.weapons.append(MYTHIC_WEAPON)
        if GLAIVE_OF_THE_CONDUITS.name not in existing_names:
            self.weapons.append(GLAIVE_OF_THE_CONDUITS)
        if MYTHIC_SPELLBOOK_KOHAH.name not in existing_names:
            self.weapons.append(MYTHIC_SPELLBOOK_KOHAH)

    def grant_all_consumables(self):
        for item in ALL_CONSUMABLES:
            self.items[item.name] = self.items.get(item.name, 0) + 1

    def best_defense(self):
        return max(
            (weapon.defense for weapon in self.carried_weapons()),
            default=0,
        )

    def effective_defense(self):
        defense = self.best_defense()
        if self.buff_is_active(self.defense_ends_at):
            defense += 2
        return defense

    def buff_is_active(self, ends_at):
        return self.routes_taken <= ends_at

    def award_gold(self, amount):
        if self.buff_is_active(self.fortune_ends_at):
            amount += (amount + 1) // 2
        self.gold += amount
        return amount

    def show_status(self):
        defense = self.best_defense()
        spirit = "Infinite" if self.infinite_health else f"{self.health}/20"
        inventory = ", ".join(
            f"{name} x{count}" for name, count in self.items.items()
        ) or "none"
        buffs = []
        for name, end_route in (
            ("Warding", self.warding_ends_at),
            ("Stoneblood", self.defense_ends_at),
            ("Fortune", self.fortune_ends_at),
        ):
            remaining = max(0, end_route - self.routes_taken)
            if remaining:
                buffs.append(f"{name} ({remaining} route(s))")
        print(
            f"\nSpirit: {spirit} | Soul coins: {self.gold} | "
            f"Soul keys: {self.keys} ({self.keys_issued}/{KEY_LIMIT} issued, "
            f"{self.keys_used} used) | "
            f"Best weapon defense: {defense} | Depths crossed: {self.routes_taken}"
        )
        print(f"Items: {inventory}")
        if self.party:
            companions = ", ".join(
                f"{member.name} ({member.weapon.name})" for member in self.party
            )
            print(f"Party: {companions}")
        if self.high_rank_knight:
            print(f"Rank: High-ranked knight of {self.god_quest_giver}")
        if buffs:
            print(f"Active effects: {', '.join(buffs)}")

    def choose_route(self):
        while True:
            prompt = (
                "\nChoose a route (1. left, 2. right, 3. up, 4. down, "
                "5. straight; or i to use an item"
            )
            if self.troll_quest_active and not self.troll_gem_obtained:
                prompt += "; or t to enter the troll habitat"
            if self.god_quest_active:
                prompt += "; or r to return the Glaive of the Conduits"
            elif (
                self.god_knight_quest_active
                and self.god_knight_champion_defeated
            ):
                prompt += "; or r to deliver the former knight"
            prompt += "; or p to manage your party"
            route = input(prompt + "): ").strip().lower()
            if route in ("p", "party"):
                self.manage_party()
                continue
            if route in ("i", "item", "items", "inventory"):
                self.use_item()
                continue
            if (
                route in ("t", "troll", "habitat")
                and self.troll_quest_active
                and not self.troll_gem_obtained
            ):
                self.enter_troll_habitat()
                continue
            if route in ("r", "return") and self.god_quest_active:
                self.return_glaive()
                continue
            if (
                route in ("r", "return")
                and self.god_knight_quest_active
                and self.god_knight_champion_defeated
            ):
                self.deliver_former_knight()
                continue
            route = ROUTE_NUMBERS.get(route, route)
            if route in ROUTES:
                return route
            print("That isn't a route. Choose one of the five directions.")

    def use_item(self):
        available = [item for item in CONSUMABLES if self.items.get(item.name, 0)]
        if not available:
            if self.items.get(GODLY_CONSUMABLE.name, 0):
                print("Your special consumable can only be used during a battle.")
            else:
                print("You don't have any items to use.")
            return

        print("Items in your pack:")
        for index, item in enumerate(available, start=1):
            print(
                f"{index}. {item.name} x{self.items[item.name]} "
                f"({item.description})"
            )
        print("Type an item number to use it, or 0 to cancel.")

        while True:
            choice = input("Use which item? ").strip()
            if choice == "0":
                return
            if choice.isdigit() and 1 <= int(choice) <= len(available):
                item = available[int(choice) - 1]
                if item.effect == "heal":
                    if self.health >= 20:
                        print("Your spirit is already whole; the item is not used.")
                        return
                    healing = min(item.strength, 20 - self.health)
                    self.health += healing
                    print(f"The {item.name} restores {healing} spirit.")
                elif item.effect == "ward":
                    self.warding_ends_at = max(
                        self.warding_ends_at, self.routes_taken + item.strength
                    )
                    print("Warding incense will protect you for the next 3 routes.")
                elif item.effect == "defense":
                    self.defense_ends_at = max(
                        self.defense_ends_at, self.routes_taken + item.strength
                    )
                    print("Stoneblood increases your defense by 2 for 3 routes.")
                else:
                    self.fortune_ends_at = max(
                        self.fortune_ends_at, self.routes_taken + item.strength
                    )
                    print("Fortune tonic increases coin rewards by 50% for 3 routes.")

                self.items[item.name] -= 1
                if self.items[item.name] == 0:
                    del self.items[item.name]
                return
            print("Enter an item number from your pack, or 0 to cancel.")

    def recruit_party_member(self):
        candidate_index = len(self.party)
        candidate_roles = (
            "a ferrypilot whose skiff was wrecked on the Styx",
            "an ashland scout pursued by the shades",
            "an exiled knight seeking to challenge Apophis",
        )
        player_name = self.story.player_name if self.story.enabled else "You"
        role = candidate_roles[candidate_index]
        print(
            f"\nOn the road, {player_name} and Apis meet {role}. "
            "They have been fighting their way through the Underworld alone."
        )
        print(
            f'{player_name}: "The road ahead is dangerous. Will you join us?"'
        )
        while True:
            answer = input("Recruit them? (yes/no): ").strip().lower()
            if answer in ("yes", "y"):
                break
            if answer in ("no", "n"):
                self.next_recruitment_depth = self.routes_taken + 5
                print("They stay behind for now. You can ask again later.")
                return
            print("Please answer yes or no.")

        name = input("Choose their name: ").strip()
        while not name:
            print("Their name cannot be blank.")
            name = input("Choose their name: ").strip()
        gender = input("Choose their gender: ").strip() or "unspecified"
        pronouns = input("Choose their pronouns: ").strip() or "they/them"

        print("Choose a personality:")
        for index, (personality, description) in enumerate(PERSONALITIES, 1):
            print(f"{index}. {personality} ({description})")
        while True:
            choice = input("Personality (1-5): ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(PERSONALITIES):
                personality = PERSONALITIES[int(choice) - 1][0]
                break
            print("Choose a personality from 1 to 5.")

        weapon_name = input(
            f"Name the weapon {name} will carry: "
        ).strip()
        while not weapon_name:
            print("A weapon name cannot be blank.")
            weapon_name = input(f"Name the weapon {name} will carry: ").strip()
        weapon = Weapon(weapon_name, "common", 1, 3, 6)
        member = PartyMember(name, gender, pronouns, personality, weapon)
        self.party.append(member)
        if len(self.party) < len(PARTY_RECRUITMENT_DEPTHS):
            self.next_recruitment_depth = PARTY_RECRUITMENT_DEPTHS[len(self.party)]
        else:
            self.next_recruitment_depth = FINAL_BOSS_DEPTH + 1
        print(
            f'{name} ({gender}, {pronouns}; {personality}) joins your party. '
            f"They carry {weapon.name}."
        )

    def manage_party(self):
        if not self.party:
            print("You have no companions yet.")
            return

        while True:
            print("\nYour companions:")
            for index, member in enumerate(self.party, 1):
                print(
                    f"{index}. {member.name} ({member.gender}, {member.pronouns}; "
                    f"{member.personality}) - {member.weapon.name}"
                )
            print("Enter a companion number to assign them a weapon, or 0 to leave.")
            choice = input("Manage which companion? ").strip()
            if choice == "0":
                return
            if not choice.isdigit() or not 1 <= int(choice) <= len(self.party):
                print("Choose a listed companion, or 0 to leave.")
                continue

            member = self.party[int(choice) - 1]
            if not self.weapons:
                print("You have no other weapons to give them.")
                continue
            print("Weapons you can assign:")
            for index, weapon in enumerate(self.weapons, 1):
                print(f"{index}. {weapon.rarity} {weapon.name} (defense {weapon.defense})")
            print("Enter a weapon number, or 0 to cancel.")
            weapon_choice = input(f"Give which weapon to {member.name}? ").strip()
            if weapon_choice == "0":
                continue
            if not weapon_choice.isdigit() or not 1 <= int(weapon_choice) <= len(self.weapons):
                print("Choose a listed weapon, or 0 to cancel.")
                continue

            new_weapon = self.weapons.pop(int(weapon_choice) - 1)
            self.weapons.append(member.weapon)
            member.weapon = new_weapon
            print(f"{member.name} equips {new_weapon.name}.")

    def show_party_story(self, depth):
        if not self.party:
            return
        member = self.party[(depth // 5 - 1) % len(self.party)]
        lines = {
            "Brave": "If Apophis stands between us and the surface, then Apophis falls.",
            "Cautious": "We should watch the road. These quiet stretches never stay quiet.",
            "Witty": "I expected the afterlife to have better travel arrangements.",
            "Compassionate": "No one should have to face this place alone again.",
            "Loyal": "You gave me a place beside you. I will not abandon it.",
        }
        print(f'\n{member.name} ({member.pronouns}): "{lines[member.personality]}"')

    def party_attack(self, enemy_name, enemy_health):
        if enemy_health <= 0:
            return enemy_health
        for member in self.party:
            damage = random.randint(1, 3) + member.weapon.defense // 3
            if member.personality == "Brave":
                damage += 2
            elif member.personality == "Loyal":
                damage += 1
            elif member.personality == "Witty" and random.random() < 0.25:
                damage += 3
            elif member.personality == "Compassionate" and self.health < 20:
                self.health = min(20, self.health + 1)
                print(f"{member.name} restores 1 spirit to you.")
            enemy_health -= damage
            print(f"{member.name} strikes {enemy_name} for {damage} damage.")
            if enemy_health <= 0:
                break
        return enemy_health

    def enemy_attack(self, minimum, maximum):
        cautious_members = sum(
            member.personality == "Cautious" for member in self.party
        )
        return max(
            0,
            random.randint(minimum, maximum) + len(self.party) - cautious_members,
        )

    def travel(self, route):
        self.routes_taken += 1
        print(f"\n{ROUTE_MESSAGE_RANDOM.choice(ROUTE_MESSAGES[route])}")

        if self.force_cave_event_next_route:
            self.force_cave_event_next_route = False
            self.enter_deep_cave()
            return

        if self.force_god_quest_next_route:
            self.force_god_quest_next_route = False
            self.offer_god_quest()
            return

        if (
            self.god_knight_quest_active
            and not self.god_knight_champion_defeated
        ):
            self.challenge_fight()
            return

        troll_quest_encounter = (
            self.routes_taken >= TROLL_QUEST_DEPTH
            and not self.troll_quest_offered
        )
        if troll_quest_encounter:
            self.offer_troll_quest()

        if self.force_kidnap_next_route:
            self.force_kidnap_next_route = False
            self.kidnapping_event()
            return
        if random.random() < KIDNAPPING_CHANCE:
            self.kidnapping_event()
            return
        if troll_quest_encounter:
            return

        if (
            len(self.party) < len(PARTY_RECRUITMENT_DEPTHS)
            and self.routes_taken >= self.next_recruitment_depth
        ):
            self.recruit_party_member()
            return

        outcome = random.choices(OUTCOMES, weights=OUTCOME_WEIGHTS, k=1)[0]
        if outcome == "event":
            self.random_event()
        elif outcome == "shop":
            self.visit_shop()
        elif outcome == "chest":
            self.find_chest()
        elif outcome == "healer":
            self.visit_healer()
        elif outcome == "challenge":
            self.challenge_fight()
        else:
            reward = random.randint(2, 6)
            actual_reward = self.award_gold(reward)
            print(
                f"You find a cache of lost offerings containing "
                f"{actual_reward} soul coins."
            )

    def offer_god_quest(self):
        if self.god_quest_offered:
            return

        self.god_quest_offered = True
        self.god_quest_active = True
        self.god_quest_giver = (
            "Persephone"
            if self.story.gender.strip().casefold() == "female"
            else "Hades"
        )
        player_name = self.story.player_name if self.story.enabled else "You"
        ruler = self.god_quest_giver

        if ruler == "Persephone":
            introduction = (
                ("ruler", "Even here, a flower finds a way to bloom. Stubborn things, flowers."),
                ("player", "Are you Persephone? I expected more thunder and fewer "
                 "judgmental flowers."),
                ("Apis", "I thought queens lived in palaces. Is the garden an upgrade?"),
                ("ruler", "Palaces are drafty. Also, the flowers are better listeners."),
                ("player", "There is no sun down here. How do they grow?"),
                ("ruler", "They manage. I am missing a weapon, not my gardening skills."),
                ("Apis", "Good. I was worried we would have to quest for a watering can too."),
            )
            conversations = (
                (
                    "Why does the Glaive of the Conduits matter so much to you?",
                    (
                        "What does the glaive protect?",
                        "Is it connected to the cycle of life and death?",
                        "Does it hold a memory that you cannot replace?",
                        "Why not let the champion keep it?",
                    ),
                    "Its conduits guide souls through their passage. Without it, "
                    "the afterlife's traffic will become a spectacular mess.",
                    "I knew the Underworld had a traffic problem. I did not expect "
                    "the solution to be a spear.",
                    "Souls deserve a safe passage. Preferably one with fewer "
                    "unexpected detours.",
                ),
                (
                    "How did the champion get hold of your glaive?",
                    (
                        "Tell me how it was taken.",
                        "Did the champion defeat your guards?",
                        "Were you there when it happened?",
                        "Could the champion have a reason for taking it?",
                    ),
                    "The champion struck during a change of watch and fled into "
                    "the arenas. It was an annoyingly well-timed bit of theater.",
                    "So, a dramatic entrance, a dramatic theft, and now we get "
                    "the dramatic cleanup.",
                    "I would prefer the champion's next performance to end with "
                    "the glaive back in my hands.",
                ),
                (
                    "Why trust me with finding it?",
                    (
                        "You could send an army. Why ask me?",
                        "What have I done to earn your trust?",
                        "Are you hoping I can reach the champion unseen?",
                        "Do you truly believe I can bring it back?",
                    ),
                    "Your path here has already shown courage, even if you did "
                    "not choose the route. The dead are terrible at giving directions.",
                    "They are also terrible at making signs. Half of them just "
                    "point ominously.",
                    "I trust your instincts. They have brought you this far, "
                    "which is either impressive or very confusing.",
                ),
                (
                    "Where should I look for the Glaive of the Conduits?",
                    (
                        "Which road leads toward the champion?",
                        "What clue should I follow?",
                        "Will the glaive be hidden in a lair?",
                        "How will I know when I am close?",
                    ),
                    "The champion seeks worthy opponents in the arenas. Listen "
                    "for the clash of weapons. The arenas are not known for being quiet.",
                    "Neither are champions. They announce themselves like "
                    "someone owes them money.",
                    "Search the spoils after each victory. The glaive is rare, "
                    "not invisible. Usually.",
                ),
                (
                    "What if the search takes a long time?",
                    (
                        "Will you wait while I keep searching?",
                        "What if another champion takes the glaive?",
                        "Can I come back here if I need help?",
                        "What happens if I cannot recover it?",
                    ),
                    "The Underworld has endured longer winters than this search. "
                    "I can wait. I have had practice.",
                    "I will remember the garden. It is the one place down here "
                    "that does not smell like a wet boot.",
                    "Return when you can. And if you find the glaive, try not "
                    "to use it as a doorstop.",
                ),
                (
                    "What will you give me if I return it?",
                    (
                        "What reward do you offer?",
                        "Can your blessing help in a fight?",
                        "I would rather know the price before I agree.",
                        "Will the reward be worth facing all those champions?",
                    ),
                    "I will give you a rare draught carrying the strength of "
                    "the Underworld. It is much more useful than a bouquet.",
                    "A healing flower would have been a nice touch, but I will "
                    "not complain about a battle draught.",
                    "Bring back my glaive and the draught is yours. No gardening "
                    "experience required.",
                ),
            )
            ending = (
                ("player", "I will search the arenas. I will try not to trample the flowers."),
                ("Apis", "I will focus on the champions. They are less delicate."),
                ("ruler", "A wise choice. The roses have thorns, and excellent aim."),
                ("ruler", "Bring the glaive home. I will put the kettle on."),
            )
        else:
            introduction = (
                ("ruler", "Welcome to the Underworld. Please keep your hands inside "
                 "the realm at all times."),
                ("player", "Hades, right? I have questions, but I suspect you "
                 "prefer answers in under ten words."),
                ("Apis", "He prefers 'state your business.' It sounds less like a "
                 "conversation."),
                ("ruler", "My Glaive of the Conduits was taken by a champion."),
                ("player", "And you want me to get it back."),
                ("ruler", "Correct. You are catching on."),
                ("Apis", "He has been practicing that joke for three thousand years."),
            )
            conversations = (
                (
                    "How was the Glaive of the Conduits stolen?",
                    (
                        "Who took it?",
                        "How did the champion get past your guards?",
                        "Why was the weapon left unprotected?",
                        "Was this an inside job?",
                    ),
                    "A champion exploited a gap in the watch and escaped with it. "
                    "The report was detailed. The excuses were longer.",
                    "Were there diagrams? There are always diagrams after a "
                    "security failure.",
                    "The champion will return what belongs to this realm. "
                    "Preferably without another report.",
                ),
                (
                    "What makes the glaive worth this effort?",
                    (
                        "What can the weapon do?",
                        "Why does the Underworld need it?",
                        "Could its power threaten the living?",
                        "Is this about your authority being challenged?",
                    ),
                    "Its conduits regulate the passage between the living and "
                    "the dead. In the wrong hands, the boundary becomes a door.",
                    "And doors are famously hard to keep closed once someone "
                    "loses the key.",
                    "This is not about my pride. If it were, the champion would "
                    "already be a decorative statue.",
                ),
                (
                    "Why should I be the one to recover it?",
                    (
                        "Send your soldiers after the champion.",
                        "What makes me qualified for this?",
                        "Are you testing me?",
                        "What happens if I refuse?",
                    ),
                    "The champion knows my soldiers and has prepared for them. "
                    "You are an unknown variable. I find those useful.",
                    "That is Hades for 'you can sneak up on somebody.'",
                    "I am giving you a choice. Do not mistake courtesy for "
                    "lack of urgency.",
                ),
                (
                    "Where will I find this champion?",
                    (
                        "Name the champion's last known location.",
                        "Where should I begin the search?",
                        "Will the arenas draw them out?",
                        "What trail did the champion leave behind?",
                    ),
                    "The champion appears in the arenas to challenge travelers. "
                    "Defeat one and inspect the spoils. The arenas are difficult "
                    "to miss.",
                    "They do have a lot of shouting. And armor. And shouting "
                    "about the armor.",
                    "The glaive is rare. You may need to defeat several champions. "
                    "Try to enjoy the exercise.",
                ),
                (
                    "What are the terms of this quest?",
                    (
                        "What exactly do you expect me to do?",
                        "Can I keep the glaive until I reach you?",
                        "What if I find it but lose it again?",
                        "Will you send help if things go wrong?",
                    ),
                    "Recover the glaive, keep it in your possession, and return "
                    "it to me. Do not sell it. I dislike paperwork.",
                    "He once made me fill out a form to borrow a chair.",
                    "That was a different chair. This weapon is not negotiable.",
                ),
                (
                    "What is my reward for doing this?",
                    (
                        "What do I receive in return?",
                        "Will you pay me for the risk?",
                        "I want a reward worthy of a god's request.",
                        "What does success earn me?",
                    ),
                    "You will receive a rare battle draught. Its power should "
                    "make the risk worthwhile. I do not offer refunds.",
                    "Good. I was worried the reward would be a stern nod and "
                    "a commemorative plaque.",
                    "Return the glaive and the draught is yours. Now go before "
                    "I revise the terms.",
                ),
            )
            ending = (
                ("player", "I will recover the Glaive of the Conduits."),
                ("Apis", "And I will try not to become an unexpected variable."),
                ("ruler", "See that you do. I have enough variables already."),
                ("ruler", "Return the glaive when the task is complete. That is all."),
            )

        def say(speaker, line):
            name = {"player": player_name, "ruler": ruler}.get(speaker, speaker)
            print(f'{name}: "{line}"')

        for speaker, line in introduction:
            say(speaker, line)

        for question, choices, ruler_reply, apis_reply, ruler_followup in conversations:
            say("ruler", question)
            for number, response in enumerate(choices, start=1):
                print(f"{number}. {response}")
            while True:
                choice = input("What do you say? ").strip()
                if choice.isdigit() and 1 <= int(choice) <= len(choices):
                    break
                print("Choose one of the listed responses.")
            say("player", choices[int(choice) - 1])
            say("ruler", ruler_reply)
            say("Apis", apis_reply)
            say("ruler", ruler_followup)

        for speaker, line in ending:
            say(speaker, line)

    def return_glaive(self):
        glaive_index = next(
            (
                index
                for index, weapon in enumerate(self.weapons)
                if weapon.name == GLAIVE_OF_THE_CONDUITS.name
            ),
            None,
        )
        if glaive_index is None:
            member = next(
                (
                    member
                    for member in self.party
                    if member.weapon.name == GLAIVE_OF_THE_CONDUITS.name
                ),
                None,
            )
            if member is None:
                print("You do not have the Glaive of the Conduits to return.")
                return
            member.weapon = Weapon("Unarmed", "none", 0, 0, 0)
        else:
            self.weapons.pop(glaive_index)
        self.god_quest_active = False
        self.god_quest_completed = True
        self.items[GODLY_CONSUMABLE.name] = (
            self.items.get(GODLY_CONSUMABLE.name, 0) + 1
        )
        print(
            f'\nYou return the Glaive of the Conduits to {self.god_quest_giver}.'
        )
        print(
            f'{self.god_quest_giver} rewards you with {GODLY_CONSUMABLE.name}. '
            "Use it in battle to strike an enemy, restore your spirit, and "
            "double your damage for the remainder of that fight."
        )
        self.offer_god_knight_quest()

    def offer_god_knight_quest(self):
        ruler = self.god_quest_giver
        player_name = self.story.player_name if self.story.enabled else "You"
        self.god_knight_quest_active = True
        print(
            f'\n{ruler}: "There is one more matter. A champion in the arenas '
            f'was once a knight in my service. Find them, defeat them, and '
            f'bring them back to me."'
        )
        print(
            f'{player_name}: "And what will happen when I bring them to you?"'
        )
        print(
            f'{ruler}: "That is for me to decide. Your task is to bring them '
            f'here alive."'
        )

    def deliver_former_knight(self):
        if (
            not self.god_knight_quest_active
            or not self.god_knight_champion_defeated
        ):
            print("You have no former knight to deliver.")
            return

        ruler = self.god_quest_giver
        self.god_knight_quest_active = False
        self.god_knight_quest_completed = True
        print(
            f"\nYou bring the defeated champion before {ruler}. "
            "The former knight confesses to betraying their order."
        )
        print(
            f"{ruler} passes judgment and kills the former knight."
        )
        print(
            f'{ruler}: "You have proven your loyalty. Will you become a '
            f'high-ranked knight in my ranks?"'
        )
        while True:
            choice = input("Accept the rank? (yes/no): ").strip().lower()
            if choice in ("yes", "y"):
                self.high_rank_knight = True
                print(
                    f"You accept and become a high-ranked knight of {ruler}."
                )
                return
            if choice in ("no", "n"):
                print(
                    f"You decline the rank, and {ruler} accepts your decision."
                )
                return
            print("Please answer yes or no.")

    def use_godly_consumable(self, enemy_health):
        if not self.items.get(GODLY_CONSUMABLE.name, 0):
            print(f"You have no {GODLY_CONSUMABLE.name}.")
            return enemy_health, False

        damage = int(enemy_health * 0.75)
        enemy_health -= damage
        self.health = 20
        self.items[GODLY_CONSUMABLE.name] -= 1
        if self.items[GODLY_CONSUMABLE.name] == 0:
            del self.items[GODLY_CONSUMABLE.name]
        print(
            f"You use {GODLY_CONSUMABLE.name}, dealing {damage} damage and "
            "restoring your spirit to full. Your attacks now deal double "
            "damage for the rest of this battle."
        )
        return enemy_health, True

    def offer_troll_quest(self):
        player_name = self.story.player_name if self.story.enabled else "You"
        print(
            "\nA shopkeeper steps into your path, holding a tiny silver bell "
            "like it might protect them."
        )
        print(
            'Shopkeeper: "At last! I need a brave adventurer to retrieve a '
            'gemstone from the troll habitat."'
        )
        print(
            f'{player_name}: "And you cannot retrieve it because you are a shopkeeper?"'
        )
        print(
            'Shopkeeper: "Correct. My sword is a wooden ruler, and my armor is '
            'an apron with a very large pocket."'
        )
        print(
            'Apis: "That pocket does look battle-tested."'
        )
        print(
            'Shopkeeper: "Five trolls guard the gemstone. Defeat all five in a '
            'row, and the gem is yours."'
        )
        print(
            f'{player_name}: "What happens if we lose?"'
        )
        print(
            'Shopkeeper: "They throw you out. Trolls are surprisingly strict '
            'about guest policies."'
        )
        print(
            'Apis: "And the reward?"'
        )
        print(
            'Shopkeeper: "Bring the gem to any shop, and I will give you the '
            'mythic Book of Whiro. It is a book of spells, a weapon, and '
            'absolutely not a cookbook."'
        )
        print(
            'Shopkeeper: "You can enter the habitat whenever you are ready. '
            'Once inside, there is no leaving until you win or get thrown out."'
        )
        self.troll_quest_offered = True
        self.troll_quest_active = True

    def enter_troll_habitat(self):
        print(
            "\nYou and Apis enter the troll habitat. The entrance seals behind you."
        )
        for troll_number in range(1, TROLLS_TO_DEFEAT + 1):
            print(f"\nTroll {troll_number} of {TROLLS_TO_DEFEAT} blocks your way.")
            if not self.fight_troll(troll_number):
                self.health = max(1, self.health)
                print("The trolls throw you out of the habitat.")
                return

        self.troll_gem_obtained = True
        self.troll_quest_active = False
        print(
            "\nThe fifth troll falls. You and Apis take the gemstone and leave "
            "the habitat."
        )
        print("Bring it to a shop to claim the promised reward.")

    def fight_troll(self, troll_number):
        troll_health = TROLL_HEALTH + len(self.party) * 12
        damage_multiplier = 1
        guarding = False
        while troll_health > 0 and self.health > 0:
            print(f"Your spirit: {self.health}/20 | Troll spirit: {troll_health}")
            print("1. Attack")
            print("2. Guard")
            print(f"3. Special attack (costs {SPECIAL_ATTACK_COST} spirit)")
            print("4. Use a Healing Draught")
            print(f"5. Use {GODLY_CONSUMABLE.name}")
            action = input("Choose your action: ").strip().lower()

            if action == BATTLE_WIN_CHEAT:
                troll_health = 0
                print("Dev code accepted. You win this battle.")
            elif action in ("1", "attack"):
                damage = random.randint(2, 6) * damage_multiplier
                troll_health -= damage
                print(f"You strike troll {troll_number} for {damage} damage.")
                guarding = False
            elif action in ("2", "guard"):
                print("You guard against the troll's next attack.")
                guarding = True
            elif action in ("3", "special"):
                if not self.infinite_health and self.health <= SPECIAL_ATTACK_COST:
                    print("You need more spirit to use a special attack.")
                    continue
                self.take_damage(SPECIAL_ATTACK_COST)
                damage = random.choices(
                    (4, 5, 6, 7, 8, 9), weights=(1, 1, 2, 3, 4, 5), k=1
                )[0] * damage_multiplier
                troll_health -= damage
                print(f"Your special attack deals {damage} damage.")
                guarding = False
            elif action in ("4", "heal", "potion"):
                if not self.items.get("Healing Draught", 0):
                    print("You have no Healing Draughts.")
                    continue
                if self.health >= 20:
                    print("Your spirit is already whole; you save the draught.")
                    continue
                healing = min(8, 20 - self.health)
                self.health += healing
                self.items["Healing Draught"] -= 1
                if self.items["Healing Draught"] == 0:
                    del self.items["Healing Draught"]
                print(f"The Healing Draught restores {healing} spirit.")
                guarding = False
            elif action in ("5", "ambrosia", "essence"):
                troll_health, used = self.use_godly_consumable(troll_health)
                if not used:
                    continue
                damage_multiplier = 2
                guarding = False
            else:
                print(
                    "Choose 1 to attack, 2 to guard, 3 for a special, "
                    "4 to heal, or 5 to use the special consumable."
                )
                continue

            troll_health = self.party_attack(f"troll {troll_number}", troll_health)
            if troll_health <= 0:
                print(f"You defeat troll {troll_number}.")
                return True

            attack = self.enemy_attack(4, 8)
            damage = max(0, attack - self.effective_defense())
            if guarding:
                damage = (damage + 1) // 2
            self.take_damage(damage)
            print(f"The troll attacks and you lose {damage} spirit.")
            if self.health <= 0:
                return False

        return troll_health <= 0

    def visit_healer(self):
        print("\nA wandering shade-healer offers treatment for 1 soul coin per spirit point.")
        if self.health >= 20:
            print("Your spirit is already whole.")
            return

        healing = min(5, 20 - self.health)
        cost = healing
        print(f"They can restore {healing} spirit for {cost} soul coins.")
        if self.gold < cost:
            print("You don't have enough soul coins for treatment.")
            return

        choice = input("Pay for treatment? (yes/no): ").strip().lower()
        if choice in ("yes", "y"):
            self.gold -= cost
            self.health += healing
            print(f"The shade-healer restores {healing} spirit.")
        else:
            print("You decline the shade-healer's offer.")

    def challenge_fight(self):
        print("\nA chained underworld champion challenges you to a duel.")
        if self.health < 15:
            print("You need at least 15 spirit to enter the arena.")
            return

        choice = input("Accept the challenge? (yes/no): ").strip().lower()
        if choice not in ("yes", "y"):
            print("You leave the arena and refuse the duel.")
            return

        champion_health = CHAMPION_HEALTH + len(self.party) * 12
        damage_multiplier = 1
        print(f"The champion enters the arena with {champion_health} spirit.")

        while champion_health > 0 and self.health > 0:
            print(f"\nYour spirit: {self.health}/20 | Champion spirit: {champion_health}")
            print("1. Attack")
            print("2. Guard")
            print(f"3. Special attack (costs {SPECIAL_ATTACK_COST} spirit)")
            print(f"4. Use {GODLY_CONSUMABLE.name}")
            action = input("Choose your action: ").strip().lower()

            if action == BATTLE_WIN_CHEAT:
                champion_health = 0
                print("Dev code accepted. You win this battle.")
            elif action in ("1", "attack"):
                damage = random.randint(2, 6) * damage_multiplier
                champion_health -= damage
                print(f"You strike the champion for {damage} damage.")
                guarding = False
            elif action in ("2", "guard"):
                print("You brace yourself and prepare to block the champion's attack.")
                guarding = True
            elif action in ("3", "special"):
                if not self.infinite_health and self.health <= SPECIAL_ATTACK_COST:
                    print("You need more spirit to use a special attack.")
                    continue
                self.take_damage(SPECIAL_ATTACK_COST)
                damage = random.choices(
                    (4, 5, 6, 7, 8, 9), weights=(1, 1, 2, 3, 4, 5), k=1
                )[0] * damage_multiplier
                champion_health -= damage
                print(
                    f"You unleash a special attack for {damage} damage, "
                    f"spending {SPECIAL_ATTACK_COST} spirit."
                )
                guarding = False
            elif action in ("4", "ambrosia", "essence"):
                champion_health, used = self.use_godly_consumable(champion_health)
                if not used:
                    continue
                damage_multiplier = 2
                guarding = False
            else:
                print(
                    "Choose 1 to attack, 2 to guard, 3 for a special attack, "
                    "or 4 to use the special consumable."
                )
                continue

            champion_health = self.party_attack("the champion", champion_health)
            if champion_health <= 0:
                break

            attack = self.enemy_attack(3, 7)
            damage = max(0, attack - self.effective_defense())
            if guarding:
                damage = (damage + 1) // 2
            self.take_damage(damage)
            if self.infinite_health:
                print("The champion attacks, but your infinite spirit cannot be broken.")
            elif guarding:
                print(f"You block the champion's attack and lose {damage} spirit.")
            else:
                print(f"The champion strikes back and you lose {damage} spirit.")

        if champion_health <= 0:
            weapon = (
                GLAIVE_OF_THE_CONDUITS
                if random.random() < GLAIVE_DROP_CHANCE
                else draw_weapon()
            )
            self.weapons.append(weapon)
            print(
                f"You defeat the champion and claim a {weapon.rarity} {weapon.name} "
                f"(defense {weapon.defense})!"
            )
            if (
                self.god_knight_quest_active
                and not self.god_knight_champion_defeated
            ):
                self.god_knight_champion_defeated = True
                print(
                    f'\nThe champion lowers their weapon. "I was once a knight '
                    f'of {self.god_quest_giver}. I betrayed the order and fled. '
                    f'You must take me back to {self.god_quest_giver}."'
                )
                print(
                    "The former knight surrenders. Return to the ruler to deliver them."
                )
        elif self.health > 0:
            print("The champion defeats you, and you retreat from the arena.")

    def final_boss_fight(self):
        weapon_power = self.best_defense()
        boss_health = FINAL_BOSS_HEALTH + len(self.party) * 40
        damage_multiplier = 1
        print("\nApophis, Lord of Chaos, bars your way after 250 depths.")
        if self.party:
            print(
                "At your side stand "
                + ", ".join(member.name for member in self.party)
                + "."
            )
        print(
            f"Your strongest weapon gives you {weapon_power * 2} bonus attack damage. "
            f"Apophis has {boss_health} spirit."
        )

        guarding = False
        while boss_health > 0 and self.health > 0:
            print(f"\nYour spirit: {self.health}/20 | Apophis's spirit: {boss_health}")
            print("1. Attack")
            print("2. Guard")
            print(f"3. Special attack (costs {SPECIAL_ATTACK_COST} spirit)")
            print("4. Use a Healing Draught")
            print(f"5. Use {GODLY_CONSUMABLE.name}")
            action = input("Choose your action: ").strip().lower()

            if action == BATTLE_WIN_CHEAT:
                boss_health = 0
                print("Dev code accepted. You win this battle.")
                break
            elif action in ("1", "attack"):
                damage = (random.randint(2, 6) + weapon_power * 2) * damage_multiplier
                boss_health -= damage
                print(f"You strike the boss with your best weapon for {damage} damage.")
                guarding = False
            elif action in ("2", "guard"):
                print("You brace yourself against the boss's next attack.")
                guarding = True
            elif action in ("3", "special"):
                if not self.infinite_health and self.health <= SPECIAL_ATTACK_COST:
                    print("You need more spirit to use a special attack.")
                    continue
                self.take_damage(SPECIAL_ATTACK_COST)
                damage = random.choices(
                    (4, 5, 6, 7, 8, 9), weights=(1, 1, 2, 3, 4, 5), k=1
                )[0]
                damage = (damage + weapon_power * 2) * damage_multiplier
                boss_health -= damage
                print(
                    f"Your special attack deals {damage} damage, spending "
                    f"{SPECIAL_ATTACK_COST} spirit."
                )
                guarding = False
            elif action in ("4", "heal", "potion"):
                if not self.items.get("Healing Draught", 0):
                    print("You have no Healing Draughts left.")
                    continue
                healing = min(8, max(0, 20 - self.health))
                self.health += healing
                self.items["Healing Draught"] -= 1
                if self.items["Healing Draught"] == 0:
                    del self.items["Healing Draught"]
                print(f"You use a Healing Draught and restore {healing} spirit.")
                guarding = False
                boss_health = self.party_attack("Apophis", boss_health)
                if boss_health <= 0:
                    if self.items.get("Healing Draught", 0):
                        unused_potions = self.items["Healing Draught"]
                        boss_health = FINAL_BOSS_HEALTH // 3
                        print(
                            f"Apophis siphons your {unused_potions} unused "
                            "Healing Draught(s) and regains strength."
                        )
                    continue
                continue
            elif action in ("5", "ambrosia", "essence"):
                boss_health, used = self.use_godly_consumable(boss_health)
                if not used:
                    continue
                damage_multiplier = 2
                guarding = False
            else:
                print(
                    "Choose 1 to attack, 2 to guard, 3 for a special, "
                    "4 to heal, or 5 to use the special consumable."
                )
                continue

            boss_health = self.party_attack("Apophis", boss_health)
            if boss_health <= 0 and self.items.get("Healing Draught", 0):
                unused_potions = self.items["Healing Draught"]
                boss_health = FINAL_BOSS_HEALTH // 3
                print(
                    f"Apophis siphons your {unused_potions} unused Healing "
                    "Draught(s) and regains strength. Use them before your final blow."
                )
                continue
            if boss_health <= 0:
                break

            attack = self.enemy_attack(17, 19)
            damage = max(0, attack - self.effective_defense())
            if guarding:
                damage = (damage + 1) // 2
            self.take_damage(damage)
            print(f"Apophis attacks and you lose {damage} spirit.")

        if boss_health <= 0:
            self.final_boss_defeated = True
            print("You defeat Apophis, Lord of Chaos.")
            return True

        print("Apophis overwhelms you.")
        return False

    def kidnapping_event(self):
        party_weapons = [
            member.weapon for member in self.party if member.weapon.name != "Unarmed"
        ]
        lost_weapons = len(self.weapons) + len(party_weapons)
        lost_coins = self.gold
        self.weapons.clear()
        for member in self.party:
            member.weapon = Weapon("Unarmed", "none", 0, 0, 0)
        self.gold = 0
        print(
            "\nKidnappers seize you and take all your weapons and "
            f"{lost_coins} soul coins ({lost_weapons} weapon(s))."
        )
        print(
            f"Escape requires {ESCAPE_ROUNDS} correct choices in a row. "
            "One mistake ends your journey."
        )

        for round_number in range(1, ESCAPE_ROUNDS + 1):
            choices = list(ESCAPE_CHOICES)
            correct_choice = random.choice(choices)
            random.shuffle(choices)
            print(f"\nEscape choice {round_number}/{ESCAPE_ROUNDS}:")
            for index, choice in enumerate(choices, start=1):
                print(f"{index}. {choice}")

            while True:
                answer = input("Choose your escape: ").strip()
                if answer.isdigit() and 1 <= int(answer) <= len(choices):
                    break
                print("Choose one of the listed options.")

            if choices[int(answer) - 1] != correct_choice:
                self.health = 0
                self.worst_ending = True
                print("The captors catch you and keep you in captivity.")
                return

            print("You evade the captors and press toward the exit.")

        print("You escape the captors, but your weapons and soul coins are gone.")

    def enter_deep_cave(self):
        print(
            "\nThe Underworld tears away around you. You are ripped from your "
            "path and dropped into a deep, lightless cave."
        )
        print(
            "Far below, something stirs. Behind you, a faint glow marks a "
            "treacherous way out."
        )
        cave_depth = 0

        while self.health > 0:
            print("\n1. Go deeper into the cave")
            print("2. Head toward the light")
            choice = input("Which way do you go? ").strip().lower()
            if choice in ("1", "deeper", "d"):
                cave_depth += 1
                if not self.fight_cave_guardian(cave_depth):
                    return
                if not self.has_weapon(MYTHIC_SPELLBOOK_KOHAH.name):
                    self.cave_guardians_defeated += 1
                    if self.cave_guardians_defeated >= CAVE_FIGHTS_FOR_SPELLBOOK:
                        self.weapons.append(MYTHIC_SPELLBOOK_KOHAH)
                        self.cave_guardians_defeated = 0
                        print(
                            "\nThe cave's deepest guardian falls. Behind it, "
                            "you find the Mythic Spellbook of Ko'ha'h."
                        )
                        print(
                            "Its pages hum with a power that seems to bend "
                            "the cave's shadows away from you."
                        )
                    else:
                        print(
                            f"You have defeated {self.cave_guardians_defeated} "
                            f"of {CAVE_FIGHTS_FOR_SPELLBOOK} cave guardians "
                            "toward the spellbook."
                        )
            elif choice in ("2", "light", "l"):
                if self.escape_deep_cave():
                    return
            else:
                print("Choose 1 to go deeper or 2 to head toward the light.")

    def fight_cave_guardian(self, cave_depth):
        guardian_health = 10 + cave_depth * 5 + len(self.party) * 12
        damage_multiplier = 1
        guarding = False
        print(
            f"\nA cave guardian blocks your way with {guardian_health} spirit."
        )

        while guardian_health > 0 and self.health > 0:
            print(
                f"\nYour spirit: {self.health}/20 | "
                f"Guardian spirit: {guardian_health}"
            )
            print("1. Attack")
            print("2. Guard")
            print(f"3. Special attack (costs {SPECIAL_ATTACK_COST} spirit)")
            print("4. Use a Healing Draught")
            print(f"5. Use {GODLY_CONSUMABLE.name}")
            action = input("Choose your action: ").strip().lower()

            if action == BATTLE_WIN_CHEAT:
                guardian_health = 0
                print("Dev code accepted. You win this battle.")
            elif action in ("1", "attack"):
                damage = random.randint(2, 6) * damage_multiplier
                guardian_health -= damage
                print(f"You strike the cave guardian for {damage} damage.")
                guarding = False
            elif action in ("2", "guard"):
                print("You brace yourself against the guardian's next strike.")
                guarding = True
            elif action in ("3", "special"):
                if not self.infinite_health and self.health <= SPECIAL_ATTACK_COST:
                    print("You need more spirit to use a special attack.")
                    continue
                self.take_damage(SPECIAL_ATTACK_COST)
                damage = random.choices(
                    (4, 5, 6, 7, 8, 9), weights=(1, 1, 2, 3, 4, 5), k=1
                )[0] * damage_multiplier
                guardian_health -= damage
                print(f"Your special attack deals {damage} damage.")
                guarding = False
            elif action in ("4", "heal", "potion"):
                if not self.items.get("Healing Draught", 0):
                    print("You have no Healing Draughts.")
                    continue
                if self.health >= 20:
                    print("Your spirit is already whole; you save the draught.")
                    continue
                healing = min(8, 20 - self.health)
                self.health += healing
                self.items["Healing Draught"] -= 1
                if self.items["Healing Draught"] == 0:
                    del self.items["Healing Draught"]
                print(f"The Healing Draught restores {healing} spirit.")
                guarding = False
            elif action in ("5", "ambrosia", "essence"):
                guardian_health, used = self.use_godly_consumable(guardian_health)
                if not used:
                    continue
                damage_multiplier = 2
                guarding = False
            else:
                print(
                    "Choose 1 to attack, 2 to guard, 3 for a special, "
                    "4 to heal, or 5 to use the special consumable."
                )
                continue

            guardian_health = self.party_attack(
                "the cave guardian", guardian_health
            )
            if guardian_health <= 0:
                print("The guardian crumbles into a heap of cave dust.")
                return True

            attack = self.enemy_attack(2 + cave_depth, 4 + cave_depth)
            damage = max(0, attack - self.effective_defense())
            if guarding:
                damage = (damage + 1) // 2
            self.take_damage(damage)
            if self.infinite_health:
                print("The guardian strikes, but your infinite spirit holds.")
            else:
                print(f"The guardian strikes you for {damage} spirit.")

        if self.health <= 0:
            print("The cave guardian overwhelms you.")
            return False
        return guardian_health <= 0

    def escape_deep_cave(self):
        print(
            "\nThe light is real, but the cave keeps changing the path. "
            "Find the right way through five turns in a row."
        )
        for round_number in range(1, CAVE_ESCAPE_ROUNDS + 1):
            choices = list(CAVE_ESCAPE_CHOICES)
            correct_choice = random.choice(choices)
            random.shuffle(choices)
            print(f"\nEscape attempt {round_number}/{CAVE_ESCAPE_ROUNDS}:")
            for index, choice in enumerate(choices, start=1):
                print(f"{index}. {choice}")

            while True:
                answer = input("Choose the way forward: ").strip()
                if answer.isdigit() and 1 <= int(answer) <= len(choices):
                    break
                print("Choose one of the listed paths.")

            if choices[int(answer) - 1] != correct_choice:
                damage = random.randint(3, 7)
                self.take_damage(damage)
                print(
                    f"The tunnel folds back on itself. You lose {damage} spirit "
                    "and are thrown deeper into the cave."
                )
                return False

            print("You find the right passage and press toward the light.")

        print("\nYou claw your way out of the deep cave and back into the Underworld.")
        has_spellbook = self.has_weapon(MYTHIC_SPELLBOOK_KOHAH.name)
        if has_spellbook:
            print(
                "The Mythic Spellbook of Ko'ha'h shields you from the "
                "kidnappers lurking outside."
            )
        elif random.random() < CAVE_KIDNAPPING_CHANCE:
            print("Kidnappers were waiting at the cave mouth!")
            self.kidnapping_event()
        else:
            print("You slip past the kidnappers gathered near the cave mouth.")
        return True

    def random_event(self):
        if random.random() < CAVE_EVENT_CHANCE:
            self.enter_deep_cave()
            return

        if (
            not self.god_quest_offered
            and random.random() < GOD_MEETING_CHANCE
        ):
            self.offer_god_quest()
            return

        weights = (85, 15) if self.buff_is_active(self.warding_ends_at) else (60, 40)
        if random.choices(("positive", "negative"), weights=weights, k=1)[0] == "positive":
            event = random.choice(
                ("healing", "gold", "bard", "pilgrim", "festival")
            )
            if event == "healing":
                healing = random.randint(3, 7)
                previous_health = self.health
                self.health = min(20, self.health + healing)
                print(
                    f"A river spirit tends to your wounds. You recover "
                    f"{self.health - previous_health} spirit."
                )
            elif event == "gold":
                reward = random.randint(4, 9)
                actual_reward = self.award_gold(reward)
                print(f"A grateful shade gives you {actual_reward} soul coins.")
            elif event == "bard":
                reward = random.randint(2, 5)
                actual_reward = self.award_gold(reward)
                print(
                    f"A phantom bard sings of your deeds and awards you "
                    f"{actual_reward} soul coins."
                )
            elif event == "pilgrim":
                healing = random.randint(2, 4)
                previous_health = self.health
                self.health = min(20, self.health + healing)
                print(
                    f"A lost pilgrim shares a drop of Lethean water. You recover "
                    f"{self.health - previous_health} spirit."
                )
            else:
                reward = random.randint(3, 6)
                actual_reward = self.award_gold(reward)
                healing = random.randint(1, 3)
                previous_health = self.health
                self.health = min(20, self.health + healing)
                print(
                    f"You join a forbidden underworld feast, gaining "
                    f"{actual_reward} soul coins and "
                    f"{self.health - previous_health} spirit."
                )
            return

        event = random.choice(
            (
                "damned_reavers",
                "hellhounds",
                "soul_rot",
                "gate_toll",
                "trap",
                "shade_thieves",
                "cinderstorm",
                "false_relic",
            )
        )
        if event == "damned_reavers":
            attack = self.enemy_attack(2, 8)
            damage = max(0, attack - self.effective_defense())
            self.take_damage(damage)
            if damage:
                print(
                    f"Damned reavers ambush you! Your defenses block "
                    f"{min(attack, self.effective_defense())} damage; you lose "
                    f"{damage} spirit."
                )
            else:
                print("Damned reavers ambush you, but your weapon turns aside their attack!")
        elif event == "hellhounds":
            attack = self.enemy_attack(3, 7)
            damage = max(0, attack - self.effective_defense())
            self.take_damage(damage)
            print(f"A pack of hellhounds attacks you. You lose {damage} spirit.")
        elif event == "soul_rot":
            damage = random.randint(2, 5)
            self.take_damage(damage)
            print(f"Soul rot grips you in the ash and you lose {damage} spirit.")
        elif event == "gate_toll":
            loss = min(self.gold, random.randint(3, 7))
            self.gold -= loss
            print(f"The ferrymen seize {loss} soul coins as a toll.")
        elif event == "shade_thieves":
            loss = min(self.gold, random.randint(1, 3))
            self.gold -= loss
            print(f"Shade thieves steal {loss} soul coins from you.")
        elif event == "cinderstorm":
            loss = min(self.gold, random.randint(1, 2))
            self.gold -= loss
            print(f"A cinderstorm destroys supplies worth {loss} soul coins.")
        elif event == "false_relic":
            loss = min(self.gold, random.randint(2, 4))
            self.gold -= loss
            print(f"A shade tricks you into buying a false relic for {loss} soul coins.")
        else:
            attack = self.enemy_attack(2, 6)
            damage = max(0, attack - self.effective_defense())
            self.take_damage(damage)
            print(f"You trigger an infernal glyph and lose {damage} spirit.")

    def find_chest(self):
        print("You discover a sealed soul-chest.")
        if self.keys == 0:
            print("You have no soul keys, so you leave it sealed.")
            return

        while True:
            choice = input(
                "Open the soul-chest (1) or save your key (2)? "
            ).strip().lower()
            if choice in ("1", "open", "y", "yes"):
                break
            if choice in ("2", "save", "n", "no"):
                print("You leave the soul-chest sealed and keep your key.")
                return
            print("Choose 1 to open the chest or 2 to save your key.")

        self.keys -= 1
        self.keys_used += 1
        loot = random.choice((None,) + CONSUMABLES)
        if loot is None:
            weapon = draw_weapon()
            self.weapons.append(weapon)
            print(
                f"You use a soul key and claim a {weapon.rarity} {weapon.name} "
                f"(defense {weapon.defense}, sells for {weapon.sale_price} soul coins)."
            )
        else:
            self.items[loot.name] = self.items.get(loot.name, 0) + 1
            print(
                f"You use a soul key and find a {loot.name}: {loot.description}."
            )
        if self.keys_issued < KEY_LIMIT and random.random() < 0.25:
            self.keys += 1
            self.keys_issued += 1
            print("A second soul key glimmers beneath the chest's dust!")

    def finish_troll_quest(self):
        if not self.troll_gem_obtained or self.troll_quest_completed:
            return

        if not self.has_weapon(MYTHIC_WEAPON.name):
            self.weapons.append(MYTHIC_WEAPON)
        self.troll_quest_completed = True
        print(
            "\nThe shopkeeper accepts the gemstone and rewards you with the "
            "mythic Book of Whiro, a spellbook weapon with defense "
            f"{MYTHIC_WEAPON.defense} that sells for {MYTHIC_WEAPON.sale_price} gold."
        )

    def visit_shop(self):
        print("\nYou enter a hidden underworld shop.")
        self.finish_troll_quest()
        while True:
            print(
                f"Soul coins: {self.gold} | Soul keys: {self.keys} "
                f"({self.keys_issued}/{KEY_LIMIT} issued, {self.keys_used} used)"
            )
            print("1. Buy a soul key (8 soul coins)")
            print("2. Buy a weapon")
            print("3. Buy a consumable")
            print("4. Sell a weapon")
            print("5. Leave the shop")
            choice = input("What would you like to do? ").strip()

            if choice == "persona5royal":
                self.gold += 10000
                print("Dev command accepted. You receive 10,000 soul coins.")
            elif choice == "persona4golden":
                self.grant_all_weapons()
                print("Dev command accepted. You receive every underworld weapon.")
            elif choice == "persona3reload":
                self.infinite_health = True
                self.health = 20
                print("Dev command accepted. Infinite spirit enabled.")
            elif choice == "persona4revival":
                self.infinite_health = True
                self.health = 20
                self.grant_all_weapons()
                self.grant_all_consumables()
                self.routes_taken = FINAL_BOSS_DEPTH - 1
                print(
                    "Dev command accepted. Infinite spirit, every weapon and "
                    "consumable, and 249 depths granted."
                )
            elif choice == "persona2innocentsin":
                self.force_kidnap_next_route = True
                print("Dev command accepted. Kidnapping will occur after the next route.")
            elif choice == "persona6":
                self.force_god_quest_next_route = True
                print(
                    "Dev command accepted. The Underworld's ruler will appear "
                    "after the next depth."
                )
            elif choice == "shinmegamitensei":
                if (
                    not self.god_knight_quest_active
                    and not self.god_knight_quest_completed
                ):
                    self.god_quest_offered = True
                    self.god_quest_active = False
                    self.god_quest_completed = True
                    if self.god_quest_giver is None:
                        self.god_quest_giver = (
                            "Persephone"
                            if self.story.gender.strip().casefold() == "female"
                            else "Hades"
                        )
                    self.offer_god_knight_quest()
                    print(
                        "Dev code accepted. The first ruler quest is considered "
                        "complete, and the former-knight quest begins."
                    )
                elif self.god_knight_quest_active:
                    print("The former-knight quest is already active.")
                else:
                    print("The former-knight quest has already been completed.")
            elif choice == "persona3fes":
                self.force_cave_event_next_route = True
                print(
                    "Dev command accepted. The cave will pull you in after "
                    "the next depth."
                )
            elif choice == "persona2eternalpunishment":
                self.routes_taken = FINAL_BOSS_DEPTH - 1
                print("Dev command accepted. You have crossed 249 depths.")
            elif choice == "persona1revelations":
                self.grant_all_consumables()
                print("Dev command accepted. You receive every consumable.")
            elif choice == "1":
                if self.keys_issued >= KEY_LIMIT:
                    print("You have reached the 15-soul-key limit for this descent.")
                elif self.gold < 8:
                    print("You don't have enough soul coins.")
                else:
                    self.gold -= 8
                    self.keys += 1
                    self.keys_issued += 1
                    print("You buy a soul key.")
            elif choice == "2":
                self.buy_weapon()
            elif choice == "3":
                self.buy_item()
            elif choice == "4":
                self.sell_weapon()
            elif choice == "5":
                print("You leave the shop.")
                return
            else:
                print("Choose 1, 2, 3, 4, or 5.")

    def buy_weapon(self):
        wares = [
            Weapon(name, rarity, defense, sale_price, buy_price)
            for rarity, weapons in WEAPONS.items()
            for name, defense, sale_price, buy_price in weapons
        ]
        print("Weapons for sale:")
        for index, weapon in enumerate(wares, start=1):
            print(
                f"{index}. {weapon.rarity} {weapon.name} "
                f"(defense {weapon.defense}) - costs {weapon.buy_price} soul coins; "
                f"resells for {weapon.sale_price}"
            )
        print("Type the weapon number to buy, or 0 to cancel.")

        while True:
            choice = input("Buy which weapon? ").strip()
            if choice == "0":
                return
            if choice.isdigit() and 1 <= int(choice) <= len(wares):
                weapon = wares[int(choice) - 1]
                if self.gold < weapon.buy_price:
                    print("You don't have enough soul coins.")
                    return
                self.gold -= weapon.buy_price
                self.weapons.append(weapon)
                print(f"You buy the {weapon.name} for {weapon.buy_price} soul coins.")
                return
            print("Enter a listed weapon number, or 0 to cancel.")

    def buy_item(self):
        print("Consumables for sale:")
        for index, item in enumerate(CONSUMABLES, start=1):
            print(
                f"{index}. {item.name} ({item.description}) - "
                f"costs {item.buy_price} soul coins"
            )
        print("Type the item number to buy, or 0 to cancel.")

        while True:
            choice = input("Buy which item? ").strip()
            if choice == "0":
                return
            if choice.isdigit() and 1 <= int(choice) <= len(CONSUMABLES):
                item = CONSUMABLES[int(choice) - 1]
                if self.gold < item.buy_price:
                    print("You don't have enough soul coins.")
                    return
                self.gold -= item.buy_price
                self.items[item.name] = self.items.get(item.name, 0) + 1
                print(f"You buy the {item.name} for {item.buy_price} soul coins.")
                return
            print("Enter a listed item number, or 0 to cancel.")

    def sell_weapon(self):
        if not self.weapons:
            print("You don't have any weapons to sell.")
            return

        for index, weapon in enumerate(self.weapons, start=1):
            print(
                f"{index}. {weapon.rarity} {weapon.name} "
                f"(defense {weapon.defense}) - sells for {weapon.sale_price} soul coins"
            )
        print("Type the weapon number to sell, or 0 to cancel.")

        while True:
            choice = input("Sell which weapon? ").strip()
            if choice == "0":
                return
            if choice.isdigit() and 1 <= int(choice) <= len(self.weapons):
                weapon = self.weapons.pop(int(choice) - 1)
                self.gold += weapon.sale_price
                print(f"You sell the {weapon.name} for {weapon.sale_price} soul coins.")
                return
            print("Enter a listed weapon number, or 0 to cancel.")

    def run(self):
        print("=== Journey Through the Underworld ===")
        self.story.choose()
        print(
            "Choose a path through the underworld (1 = left, 2 = right, 3 = up, "
            "4 = down, 5 = straight; type i to use an item or p to manage your "
            "party before choosing a path). "
            "Each path may lead to a haunting, hidden shop, soul-chest, supply "
            "cache, shade-healer, or arena. Soul-chests can contain weapons or "
            "consumables. "
            "Soul-chests are more common than any other encounter. Three "
            "companions can join you as you descend."
        )
        print("Merciful spirits are more likely to appear than curses.")
        print(
            "You begin with 3 soul keys. A soul-chest consumes a key to reveal loot. "
            "Apophis, Lord of Chaos, awaits after 250 depths."
        )

        while self.health > 0:
            self.show_status()
            route = self.choose_route()
            self.travel(route)
            if self.routes_taken % 5 == 0:
                self.story.show_dialogue(self.routes_taken)
                self.show_party_story(self.routes_taken)
            if self.health > 0 and self.routes_taken >= FINAL_BOSS_DEPTH:
                self.final_boss_fight()
                break

        if self.worst_ending:
            print(
                "\nWORST ENDING: You are forced into eternal suffering and slavery "
                "under the captors."
            )
        elif self.health <= 0:
            print("\nYour spirit fades. The underworld remembers your name.")
        elif self.final_boss_defeated:
            print(
                "\nGODHOOD ENDING: Having defeated Apophis, Lord of Chaos, you "
                "ascend to godhood, regardless of your weapons or keys."
            )
            if (
                self.keys_used >= KEY_LIMIT
                and any(
                    weapon.rarity == "legendary"
                    for weapon in self.carried_weapons()
                )
            ):
                print(
                    "\nKING EPILOGUE: With a legendary weapon and 15 keys used, "
                    "your godlike legend also crowns you King of the Underworld."
                )
        elif self.gold >= GOOD_ENDING_GOLD:
            print(
                "\nGOOD ENDING: With your hard-earned soul coins, you claim a "
                "shadow keep and become a respected lord of the underworld."
            )
        else:
            print(
                "\nBAD ENDING: Your soul purse is too light to earn a place among "
                "the underworld lords. The gates cast you back to the mortal world."
            )
        if self.party:
            companions = ", ".join(member.name for member in self.party)
            print(
                f"Your journey through the Underworld is shared with {companions}."
            )
        print(
            f"Final tally: {self.gold} soul coins, {self.keys} soul key(s), "
            f"{self.keys_used} soul key(s) used."
        )


if __name__ == "__main__":
    KingdomGame().run()
