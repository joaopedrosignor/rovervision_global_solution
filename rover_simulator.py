"""
Simulador 2D do rover.

O rover é controlado por comandos vindos do detector de gestos.
"""

from dataclasses import dataclass, field
from typing import List, Tuple
import math
import time

from config import ROVER_SPEED, ROVER_SIZE, SAMPLE_RADIUS, COLLISION_RADIUS


@dataclass
class RoverState:
    x: int = 390
    y: int = 280
    direction: str = "EAST"
    status: str = "ONLINE"
    samples_collected: int = 0
    collision: bool = False
    last_command: str = "STOP"
    popup_title: str = ""
    popup_subtitle: str = ""
    popup_time: float = 0.0
    popup_type: str = "info"


@dataclass
class RoverSimulator:
    width: int
    height: int
    state: RoverState = field(default_factory=RoverState)

    def __post_init__(self):
        self.obstacles: List[Tuple[int, int, int]] = [
            (145, 120, 30),
            (320, 180, 24),
            (560, 105, 28),
            (615, 370, 35),
            (205, 430, 25),
        ]
        self.samples: List[Tuple[int, int]] = [
            (510, 255),
            (115, 355),
            (650, 455),
        ]
        self.base = (60, 60, 80, 55)

    def reset(self):
        self.state = RoverState()

    def clear_samples_count(self):
        self.state.samples_collected = 0

    def update(self, command: str):
        self.state.last_command = command

        if command == "EMERGENCY":
            self.state.status = "EMERGENCY LOCK"
            return

        self.state.status = "ONLINE"

        next_x = self.state.x
        next_y = self.state.y

        if command == "FORWARD":
            if self.state.direction == "EAST":
                next_x += ROVER_SPEED
            elif self.state.direction == "WEST":
                next_x -= ROVER_SPEED
            elif self.state.direction == "NORTH":
                next_y -= ROVER_SPEED
            elif self.state.direction == "SOUTH":
                next_y += ROVER_SPEED

        elif command == "LEFT":
            next_x -= ROVER_SPEED
            self.state.direction = "WEST"

        elif command == "RIGHT":
            next_x += ROVER_SPEED
            self.state.direction = "EAST"

        elif command == "UP":
            next_y -= ROVER_SPEED
            self.state.direction = "NORTH"

        elif command == "DOWN":
            next_y += ROVER_SPEED
            self.state.direction = "SOUTH"

        elif command == "COLLECT":
            self._collect_sample()
            return

        elif command == "STOP":
            return

        next_x = max(ROVER_SIZE, min(self.width - ROVER_SIZE, next_x))
        next_y = max(ROVER_SIZE, min(self.height - ROVER_SIZE, next_y))

        if self._would_collide(next_x, next_y):
            self.state.collision = True
            self.state.status = "COLLISION RISK"
        else:
            self.state.collision = False
            self.state.x = next_x
            self.state.y = next_y

    def _would_collide(self, x: int, y: int) -> bool:
        for ox, oy, radius in self.obstacles:
            dist = math.dist((x, y), (ox, oy))
            if dist < radius + COLLISION_RADIUS:
                return True
        return False

    def _collect_sample(self):
        remaining = []
        collected_now = False

        for sx, sy in self.samples:
            dist = math.dist((self.state.x, self.state.y), (sx, sy))

            if dist <= SAMPLE_RADIUS + 45 and not collected_now:
                self.state.samples_collected += 1
                collected_now = True
            else:
                remaining.append((sx, sy))

        self.samples = remaining

        if collected_now:
            self.state.status = "SAMPLE COLLECTED"
            self.state.popup_title = "SAMPLE COLLECTED"
            self.state.popup_subtitle = "Amostra enviada para analise"
            self.state.popup_type = "success"
            self.state.popup_time = time.time()
        else:
            self.state.status = "NO SAMPLE NEARBY"

    def distance_to_base(self) -> int:
        bx, by, bw, bh = self.base
        center = (bx + bw // 2, by + bh // 2)
        return int(math.dist((self.state.x, self.state.y), center))
