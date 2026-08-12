import random

from endstone import ColorFormat
from endstone.level import Location
from endstone.plugin import Plugin

from endstone_unable_to_play.listener import EventListener

messages = [
    "Bro why are you still playing this freak server?",
    "Hi twin, just get a job",
    "Get a life bro"
]
class UnableToPlay(Plugin):
    api_version = "0.11"

    def on_enable(self) -> None:
        self.register_events(EventListener(self))
        self.server.scheduler.run_task(self, self.send_message, delay=6000)
        self.server.scheduler.run_task(self, self.random_clear_inventory, delay=6000)
        self.server.scheduler.run_task(self, self.random_kill, delay=36000)
        self.server.scheduler.run_task(self, self.random_teleport, delay=72000)
        self.logger.info(f"{ColorFormat.GREEN}Enabled. Delete this freak plugin now!!!")

    def on_disable(self) -> None:
        self.logger.info(f"{ColorFormat.RED}Disabled. Congratulations!! you are allowed to play again")

    def send_message(self) -> None:
        message = random.choice(messages)

        for player in self.server.online_players:
            player.send_message(message)

        delay = random.choice([6000, 12000])
        self.server.scheduler.run_task(self, self.send_message, delay=delay)

    def random_clear_inventory(self) -> None:
        players = list(self.server.online_players)
        if players:
            player = random.choice(players)
            player.inventory.clear()
            player.send_error_message("Your inventory got cleared!!")
        delay = random.choice([6000, 12000])
        self.server.scheduler.run_task(self, self.random_clear_inventory, delay=delay)

    def random_kill(self) -> None:
        players = list(self.server.online_players)
        if players:
            player = random.choice(players)
            player.kill()
            player.send_error_message("LOSERRR!!")
        delay = random.choice([36000, 72000])
        self.server.scheduler.run_task(self, self.random_kill, delay=delay)

    def random_teleport(self) -> None:
        players = list(self.server.online_players)

        if players:
            player = random.choice(players)
            location = player.location

            x = location.x + random.randint(-1000, 1000)
            y = random.randint(60, 120)
            z = location.z + random.randint(-1000, 1000)

            player.teleport(
                Location(
                    location.dimension,
                    x,
                    y,
                    z
                )
            )
        delay = random.choice([72000, 144000])
        self.server.scheduler.run_task(self, self.random_teleport, delay=delay)
