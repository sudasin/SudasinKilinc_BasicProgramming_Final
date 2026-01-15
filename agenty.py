import time
import random
import json

SAVE_FILE = "save.json"

class Viruses:
    def __init__(self, loc, combo, rewards, obs_q, obs_b, obs_s, check_time=False, duration_time=0, risky_final=False, name=""):
        self.loc = loc
        self.combo = combo
        self.rewards = rewards
        self.obs_q = obs_q
        self.obs_b = obs_b
        self.obs_s = obs_s
        self.check_time = check_time
        self.duration_time = duration_time
        self.risky_final = risky_final
        self.name = name

class Game_Flow:
    def __init__(self):
        self.loyalty = 10
        self.stage = 0
        self.progress = 0
        self.inventory = ["netoff", "repstop","memclean","cacheclean","looplock","fireball",]
        self.risky_item = []

        self.items_check = False # I got error because without this line boss items would be added again and again breaking the game flow

        self.item_description = {
        "netoff": "Cut network connection (basic).",
        "repstop": "Stop replication (basic).",
        "memclean": "Main memory cleaner (basic).",
        "cacheclean": "Cache cleaner (basic).",
        "looplock": "Lock repetition loop (basic).",
        "exereset": "Executable File Reset (clean .exe and .dll files) (mid).",
        "firewall": "Firewall (filters internet-based replication) (mid).",
        "gwcut": "Gateway Cutoff (deeply cuts the connection) (advanced).",
        "dfirewall": "Deep Firewall (advanced-level filtering) (advanced).",
        "replock": "Replication Lock (prevents replication).",
        "quarantine": "System Quarantine (isolates the system, used after cleanup).",
        "override": "Risky item obtained from an unknown source (chance).",
        "rollback": "Risky item obtained from an unknown source (chance)." }

        self.viruses = self.viruses_detail()

    def viruses_detail(self):
        Dossier = Viruses(
            loc="CPU , Cache Memory",
             combo= ["looplock", "cacheclean"],
             rewards=["exereset"],
            obs_q= ("QBS QUICK SCANNING\n" "Threat Detected\n" "Family: File Infector\n" "Name: Dossier (Level 1)\n" ),
            obs_b= ("QBS BEHAVIOUR ANALYSING\n"  "Triggers again when a file is opened"),
            obs_s= ("QBS SIGNATURE SCANNING\n" "Infects .dll files, cleared in 2 steps."),
            name="Dossier",
         )
        wormy = Viruses(
            loc="Ram , Main Memory",
            combo= ["netoff", "repstop", "memclean"],
            rewards=["firewall"],
            obs_q= ("QBS QUICK SCANNING\n" "Threat Detected\n" "Family: Worm\n" "Name: Wormy Woooooorm (Level 1)\n" ),
            obs_b= ("QBS BEHAVIOUR ANALYSING\n"  "Replicates when internet access is available"),
            obs_s= ("QBS SIGNATURE SCANNING\n" "infects the network stream, cleared in 3 steps"),
            name="Wormy Woooooorm",
        )
        iate = Viruses(
            loc="Disk",
            combo= ["firewall", "exereset"],
            rewards=[],
            obs_q= ("QBS QUICK SCANNING\n" "Threat Detected\n" "Family: File Infector\n" "Name: I AtE YoUr FIles?????????????????????!!!??? (Level 3)\n" ),
            obs_b= ("QBS BEHAVIOUR ANALYSING\n"  "When internet access is available, it contaminates files and repeats"),
            obs_s= ("QBS SIGNATURE SCANNING\n" "infects the network,file stream, cleared in 2 steps"),
            name="I AtE YoUr FIles?????????????????????!!!???",
        )
        megametsi = Viruses(
            loc="Network",
            combo= ["gwcut", "replock", "dfirewall", "exereset", "quarantine"],
            rewards=[],
            obs_q= ("QBS QUICK SCANNING\n" "Threat Detected\n" "Family: Worm\n" "Name: MegaMetsi (Level 5)\n" ),
            obs_b= ("QBS BEHAVIOUR ANALYSING\n"  "Replication persists under multiple conditions, acceleration observed when external paths remain open, containment attempts degrade over time"),
            obs_s= ("QBS SIGNATURE SCANNING\n" "Primary anchor not located within local memory, residual activity survives conventional shutdown, cleared in 5 steps"),
            check_time= True,
            duration_time= 40,
            name="MegaMetsi",
        )
        sin = Viruses(
            loc="Network, disk, ram",
            combo= [],
            rewards=[],
            obs_q= ("QBS QUICK SCANNING\n" "Threat Detected\n" "Family: Unknown (Hybrid?)\n" "Name: 57Sin1 (Level 571)\n" ),
            obs_b= ("QBS BEHAVIOUR ANALYSING\n"  "DATA CORRUPTED It DoEs nOt hAve to do ANYTHING."),
            obs_s= ("QBS SIGNATURE SCANNING\n" "NO RELIABLE OUTPUT"),
            check_time= True,
            duration_time= 60,
            risky_final=True,
            name="57Sin1",
        )

        return [Dossier, wormy, iate, megametsi, sin]
        

    def save(self):
        data = {
            "loyalty": self.loyalty,
            "stage": self.stage,
            "progress": self.progress,
            "inventory": self.inventory,
            "risky_items": self.risky_item,
            "item_check": self.items_check
        }
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("Saved")
    def load(self):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.loyalty = int(data.get("loyalty", 10))
            self.stage = int(data.get("stage", 0))
            self.progress = int(data.get("progress", 0))
            self.inventory = list(data.get("inventory", []))
            self.risky_item = list(data.get("risky_items", []))
            self.items_check = bool(data.get("item_check", False)) #i use bool,so the game state stays correct even if the saved data is messy

            print("loaded")
        except FileNotFoundError:
            print("cant find file")
        except json.JSONDecodeError:
            print("save invalid")
        except Exception:
            print("save invalid")


    def enter(self):
            input("(Maybe You Should Click Enter?)")

    def agent_speak(self):
        print("...booting agent console")
        time.sleep(0.5)
        print("So… you managed to get into this file, huh?")
        time.sleep(0.4)
        print("Then I probably managed to send a message back in time.")
        time.sleep(0.4)
        print("I’m holding incredibly important information—though anything from the future is important anyway. But did you really think I give it up so easily?")
        time.sleep(0.4)
        print("If you are not an idiot, then prove you are a good programmer beat the viruses.")
        self.enter()

    def agent_pause(self):
        print("I didn’t expect people from your time to be this capable, honestly.Since you left us no resources, I assumed you were completely incompetent.Looks like I was wrong.Check your inventory. You might find new tools.")
        self.enter()

    def show_inventory(self):
        print("\nINVENTORY")
        for code in self.inventory:
            print(f"- {code}: {self.item_description.get(code, '')}")

        print("\nRISKY ITEMS")
        if not self.risky_item:
            print("- (none)")
        else:
            for code in self.risky_item:
                print(f"- {code}: {self.item_description.get(code, '')}")
        print("")
    
    
    
    def show_help(self, virus):
        print("\nHELP")
        print("Commands:")
        print("Press q / b / s :QBS scans")
        print("Type inv        :inventory")
        print("Type help       :this help")
        print("Type save       :save game")
        print("Type load       :load save")
        print("")
        if virus.risky_final:
            print("Final node:")
            print("!!! QBS is unreliable.")
            print("!!! Only risky item NAMES can do anything.")
        else:
            left = len(virus.combo) - self.progress
            print("This node:")
            print(f"!!! Steps remaining: {left}")
            if virus.check_time:
                print("!!! Timed node (time up => loyalty -3, timer resets).")
            if self.risky_item:
                print(f"!!! Risky available: {', '.join(self.risky_item)}")
        print("")

    
    
    
    def lose_now(self):
        print("I wasn’t wrong. You never deserved this information.")
        raise SystemExit

    def something_wrong(self, mesaj):
        self.loyalty -= 1
        self.progress = 0
        print(mesaj)
        print(f"Loyalty: {self.loyalty}/10")
        if self.loyalty <= 0:
            self.lose_now()
    def time_uptwo(self):
        self.loyalty -= 3
        self.progress = 0
        print("\nTIME UP TIMEEEEUPPPPPPP!!!!!. Loyalty -3")
        print(f"Loyalty: {self.loyalty}/10")
        if self.loyalty <= 0:
            self.lose_now()

    def risky_sit(self, code):
        if code not in self.risky_item:
            self.something_wrong("You don't have that risky item.") #important for me because i skip this part and i got a error
            return False

        self.risky_item.remove(code)
        success = random.choice([True, False])
        if success:
            return True

        self.loyalty -= 2
        print("Risky failed. Loyalty -2") #when we used risky items and dont go well we loose too much loyalty
        print(f"Loyalty: {self.loyalty}/10")
        if self.loyalty <= 0:
            self.lose_now()
        return False
    
    def print_virus_block(self, s):
        print("\n===========")
        print(f"Loc: {s.loc}")
        print("=============")
        print("Asking for 'help' is one of the most important traits of a programmer, isn’t it?.\n")

    def print_qbs(self, s, cmd):
        if cmd == "q":
            print(s.obs_q)
        elif cmd == "b":
            print(s.obs_b)
        else:
            print(s.obs_s)

    def ara_sahne(self):
        print("\n...")
        print("...")
        junk = "".join(random.choice("abcdefghijklmnopqrstuvwxyz0123456789571571571571571571571571SIN571571571571571") for _ in range(9))
        print(junk)
        print("SOMEONE HAS ACCESSED YOUR NETWORK. YOU ARE AT RISK.")
        print("BHeh. Seems your job just got harder.Fail to deal with this in time, and my LOYALTY in you starts to fade.")
        self.enter()

    def winner_winner(self, v):
        for code in v.rewards:
            if code not in self.inventory:
                self.inventory.append(code)
        self.agent_pause()

        if v.name.startswith("I AtE YoUr"):
            if "override" not in self.risky_item:
                self.risky_item.append("override")
            if "rollback" not in self.risky_item:
                self.risky_item.append("rollback")

            self.ara_sahne()

            if not self.items_check:
                for code in ["gwcut", "dfirewall", "replock", "quarantine"]:
                    if code not in self.inventory:
                        self.inventory.append(code)
                self.items_check = True

    def run(self):
        self.agent_speak()
        while self.stage < len(self.viruses):
            v = self.viruses[self.stage]
            self.progress = 0

            self.print_virus_block(v)

            if v.risky_final:
                self.fight_final(v)
            else:
                self.fight_normal(v)

            self.stage += 1

        print("Huh. You humans really are something. Looks like i hand over the information you wanted.")


    def fight_normal(self, s):
        end_time = None
        if s.check_time:
            end_time = time.time() + s.duration_time

        expected = s.combo[:]
        while True:
            if s.check_time:
                remaining = int(end_time - time.time())
                print(f"TIME LEFT: {max(0, remaining)}s | Loyalty: {self.loyalty}/10")
                if remaining <= 0:
                    self.time_uptwo()
                    end_time = time.time() + s.duration_time
                    continue

            cmd = input("> ").strip().lower()
            if cmd == "help":
                self.show_help(s)
                continue
            if cmd == "inv":
                self.show_inventory()
                continue
            if cmd == "save":
                self.save()
                continue
            if cmd == "load":
                self.load()
                continue

            if cmd in ("q","b","s"):
                self.print_qbs(s, cmd)
                continue

            if cmd in ("override","rollback"):
                if self.risky_sit(cmd):
                    self.winner_winner(s)
                    return
                continue

            if cmd not in self.inventory:
                self.something_wrong("You are just spouting nonsense. Amusing. really.")
                continue

            needed = expected[self.progress]
            if cmd == needed:
                self.progress += 1
                if self.progress >= len(expected):
                    self.winner_winner(s)
                    return
                continue
            self.something_wrong("Somethings WroNg.YOU IDIOT")

    def fight_final(self, v):
        end_time = time.time() + v.duration_time

        while True:
            remaining = int(end_time - time.time())
            print(f"TIME LEFT: {max(0, remaining)}s | Loyalty: {self.loyalty}/10")
            if remaining <= 0:
                self.time_uptwo()
                end_time = time.time() + v.duration_time
                continue
            cmd = input("> ").strip().lower()
            if cmd == "help":
                self.show_help(v)
                continue
            if cmd == "inv":
                self.show_inventory()
                continue
            if cmd == "save":
                self.save()
                continue
            if cmd == "load":
                self.load()
                continue

            if cmd in ("q", "b", "s"):
                self.print_qbs(v, cmd)
                continue

            if cmd in ("override", "rollback"):
                if self.risky_sit(cmd):
                    print("Preventing a future like ours requires taking risks.You did exactly that. Well done.")
                    raise SystemExit
                continue
            self.something_wrong("No effect.Like.YOu!!")


if __name__ == "__main__":
    game = Game_Flow()

    start = input("Go on, press Enter the key you always trust.If you ever want to come back, don’t forget: you have to type load.Just don’t expect me to be the same. ").strip().lower()
    if start == "load":
        game.load()

    game.run()

