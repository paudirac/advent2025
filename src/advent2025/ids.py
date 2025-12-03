import logging
from dataclasses import dataclass
from utils import flatten


log = logging.getLogger(__name__)


def ranges(lines):
    line, *rest = lines
    return line.split(',')


def split_half(s):
    h, r = divmod(len(s), 2)
    if r != 0:
        raise Exception(f'{s} is not an even string')
    return s[:h], s[h:]

def is_valid_id(the_id):
    if the_id.startswith('0'):
        return False
    try:
        left, right = split_half(the_id)
        return left != right
    except:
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
