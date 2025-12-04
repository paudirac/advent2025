from dataclasses import dataclass


@dataclass
class Bank:
    spec: list[str]

    @classmethod
    def from_spec(cls, spec):
        return cls(spec=spec)

    def max_joltage(self):
        nums = []
            
        return 0
        


def read_banks(lines):
    return [Bank.from_spec(spec=line) for line in lines]

def largest(nums):
    winner, position = nums[0], 0
    i = position
    while i < len(nums):
        candidate = nums[i]
        if candidate > winner:
            winner = candidate
            position = i
        i += 1
    return winner, position
