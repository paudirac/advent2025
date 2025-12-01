from dataclasses import dataclass

@dataclass(frozen=True)
class Dial:
    dial: int

    def apply(self, rotation: str) -> 'Dial':
        direction, amount = rotation[0], int(rotation[1:])
        dial = self.dial
        match direction:
            case 'L':
                dial = (self.dial - amount) % 99
            case 'R':
                dial = (self.dial + amount) % 99
        return Dial(dial)
