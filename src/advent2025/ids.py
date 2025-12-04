from functools import reduce
import logging
from dataclasses import dataclass
from utils import flatten


log = logging.getLogger(__name__)


def ranges(lines):
    line, *rest = lines
    return line.split(',')


def repeat(sequence: str, times: int=2) -> str:
    return sequence * times

def substrings(string, step):
    # pivot_point, _ = divmod(len(string), parts)
    # parts = []
    # for i in range(pivot_point, len(string) + 1, pivot_point):
    #     parts.append(string[i:i+1])
    # return parts
    parts = []
    for i in range(0, len(string), step):
        if part := string[i*step:i*step+1]:
            parts.append(part)
    return parts



def is_valid_id(the_id):
    if the_id.startswith('0'):
        return False
    if len(the_id) == 1:
        return True
    for i in range(1, len(the_id)):
        d, r = divmod(len(the_id), i)
        if r == 0:
            seq = the_id[:i]
            invalid = seq * d == the_id
            if invalid:
                return False
    return True
    
@dataclass
class Range:
    spec: str

    @classmethod
    def from_spec(cls, spec):
        return cls(spec=spec)

    def invalids(self):
        init, fin = self.spec.split('-')
        init, fin = int(init), int(fin)
        _invalids = []
        for i in range(init, fin + 1):
            s = str(i)
            if not is_valid_id(s):
                _invalids.append(i)
        return _invalids


def add_up_all_invalid_ids(lines):
    rngs = [Range.from_spec(rng) for rng in ranges(lines)]
    invalids = flatten([rng.invalids() for rng in rngs])
    return sum(invalids)
