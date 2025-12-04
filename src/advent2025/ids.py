import logging
from dataclasses import dataclass
from utils import flatten


log = logging.getLogger(__name__)


def ranges(lines):
    line, *rest = lines
    return line.split(',')


def repeat(sequence: str, times: int=2) -> str:
    return sequence * times


def is_valid_id(the_id):
    log.debug(f'{the_id=}')
    if the_id.startswith('0'):
        return False
    half_point, rest = divmod(len(the_id), 2)
    log.debug(f'{half_point=}, {rest=}')
    if rest:
        return True
    sequence = the_id[:half_point]
    log.debug(f'{sequence=}')
    repetitions = repeat(sequence, 2)
    log.debug(f'{repetitions=}')
    return repetitions != the_id
    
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
