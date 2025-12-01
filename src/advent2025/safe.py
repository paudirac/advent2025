from dataclasses import dataclass
from utils import flatten

@dataclass(frozen=True)
class Dial:
    dial: int

    def apply(self, rotation: str) -> 'Dial':
        direction, amount = rotation[0], int(rotation[1:])
        dial = self.dial
        match direction:
            case 'L':
                dial = (self.dial - amount) % 100
            case 'R':
                dial = (self.dial + amount) % 100
        return Dial(dial)


def password(rotations, dial_start=50):
    count = 0
    dial = Dial(dial=dial_start)
    for rotation in rotations:
        dial = dial.apply(rotation)
        if dial.dial == 0:
            count += 1
    return count

def expand(rotation):
    direction, amount = rotation[0], int(rotation[1:])
    return [f'{direction}1' for _ in range(amount)]

def password_0x434C49434B(rotations, dial_start=50):
    new_rotations = flatten([expand(rotation) for rotation in rotations])
    return password(new_rotations, dial_start=dial_start)
