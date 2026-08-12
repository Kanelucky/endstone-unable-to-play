import random

from endstone import ColorFormat
from endstone.event import PlayerJoinEvent, event_handler, PlayerDeathEvent, EventPriority, PlayerChatEvent, \
    PlayerJumpEvent, BlockBreakEvent, BlockPlaceEvent
from endstone.plugin import Plugin

messages = [
    "Crack!",
    "You are not 20",
    "Stop!",
    "Who told you to jump?",
    "No",
    "Denied",
    "Bro thought he could jump"
]
messages1 = [
    "Why did you break me?",
    "Stop",
    "FUCK IT",
    "What's wrong with you?"
]
messages2 = [
    "Bro just stfu loser",
    "Nobody asked",
    "Please stop yapping",
    "Who gave you chat permissions?",
    "Bro thinks anyone cares",
    "Interesting opinion. Unfortunately, no"
]
messages3 = [
    "Why are you placing me?",
    "Stop",
    "FUCK IT",
    "What's wrong with you?",
    "No",
    "Don't put me there",
    "I don't wanna be here",
    "Who told you to place me?",
]
jump_count = 0


class EventListener:
    def __init__(self, plugin: Plugin) -> None:
        self._plugin = plugin
        self.jump_counts = {}
        self.jump_limits = {}

    @event_handler(priority=EventPriority.MONITOR)
    def on_player_join(self, event: PlayerJoinEvent):
        player = event.player
        player.send_title("Hey twin, you should get a job instead of playing on this freak server", "",10, 60, 20)

    @event_handler(priority=EventPriority.HIGHEST)
    def on_player_death(self, event: PlayerDeathEvent):
        player = event.player
        self.jump_counts[player.name] = 0
        self.jump_limits[player.name] = random.choice([50, 200])
        player.send_title("HAHAHA", "LOSERRR", 10, 60, 20)

    @event_handler
    def on_player_chat(self, event: PlayerChatEvent):
        player = event.player
        player.send_message(f"{ColorFormat.RED}{random.choice(messages2)}")

    @event_handler
    def on_player_jump(self, event: PlayerJumpEvent):
        player = event.player

        self.jump_counts[player.name] = (
                self.jump_counts.get(player.name, 0) + 1
        )

        limit = self.jump_limits.setdefault(
            player.name,
            random.choice([50, 200])
        )

        if self.jump_counts[player.name] >= limit:
            player.health = 0

        player.send_error_message(random.choice(messages))

    @event_handler
    def on_block_break(self, event: BlockBreakEvent):
        player = event.player
        if random.random() < 0.5:
            event.is_cancelled = True
            message = f"{ColorFormat.RED}{event.block.type}: {random.choice(messages1)}"
            player.send_message(message)

    @event_handler
    def on_block_place(self, event: BlockPlaceEvent):
        player = event.player
        if random.random() < 0.5:
            event.is_cancelled = True
            message = f"{ColorFormat.RED}{event.block.type}: {random.choice(messages3)}"
            player.send_message(message)
