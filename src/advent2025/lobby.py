from dataclasses import dataclass


@dataclass
class Bank:
    spec: list[str]

    @classmethod
    def from_spec(cls, spec):
        return cls(spec=spec)

    def max_joltage_old(self):
        nums = []
        for i in range(len(self.spec)):
            first , rest = self.spec[i], self.spec[i+1:]
            for j in range(len(rest)):
                second = rest[j]
                nums.append(int(first + second))
        winner, _ = largest(nums)
        return winner

    def max_joltage(self):
        return self.max_joltage_old()
        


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
