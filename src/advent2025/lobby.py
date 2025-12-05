from dataclasses import dataclass
from functools import reduce


@dataclass
class Bank:
    spec: list[str]

    @classmethod
    def from_spec(cls, spec):
        return cls(spec=spec)

    def max_joltage(self):
        nums = []
        for i in range(len(self.spec)):
            first , rest = self.spec[i], self.spec[i+1:]
            for j in range(len(rest)):
                second = rest[j]
                nums.append(int(first + second))
        winner, _ = largest(nums)
        return winner

    def largest_joltage(self):
        nums = [int(c) for c in self.spec]
 
        while len(nums) > 12:
            winner = max_remove_one(nums)
            nums = [int(c) for c in str(winner)]

        return sum(e*(10**pow) for pow, e in enumerate(reversed(nums)))

def max_remove_one(nums: list[int]) -> list[int]:
    def remove_at(i, nums):
        return nums[:i] + nums[i+1:]
    candidates = []
    for i in range(len(nums)):
        candidate = remove_at(i, nums)
        c = sum(e * (10 ** pow) for pow, e in enumerate(reversed(candidate)))
        candidates.append(c)
    largest = max(candidates)
    return largest
 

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


def total_output_joltage(lines):
    banks = read_banks(lines)
    return sum(bank.max_joltage() for bank in banks)

def total_largest_joltage(lines):
    banks = read_banks(lines)
    return sum(bank.largest_joltage() for bank in banks)
