#!/usr/bin/env python3

UNITS = ['trillion', 'billion', 'million', 'thousand', '']
DIGITS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
TENS = ['ten', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']
TEENS = ['ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen']


def _convert_number_below_1000(n: int, last_part: bool = True):
    if n < 10:
        return DIGITS[n]

    parts = []
    h, m = divmod(n, 100)
    if h != 0:
        parts.append(f'{DIGITS[h]} hundred')
        if m != 0 and last_part:
            parts.append('and')

    if 10 <= m < 20:
        parts.append(TEENS[m - 10])
        return ' '.join(parts)

    a, b = divmod(m, 10)
    if a != 0 and b != 0:
        left = TENS[a-1]
        right = DIGITS[b]
        parts.append(f'{left}-{right}')
    elif a != 0:
        parts.append(TENS[a-1])
    elif b != 0:
        parts.append(DIGITS[b])
    else:
        # Nothing to do. The input number is a multiple of one hundred.
        pass

    return ' '.join(parts)


LIMIT = 10 ** 15


def number_to_words(n: int):
    if not isinstance(n, int):
        raise TypeError('The input value must be an integer')
    if n < 0 or n >= LIMIT:
        raise ValueError(f'The value must be positive and less than {LIMIT}')

    s = str(n)
    length = len(s)
    lo, parts = length % 3, []
    if lo != 0:
        v = _convert_number_below_1000(int(s[:lo], False))
        parts.append(v)
    while lo < length:
        hi = lo + 3
        p = s[lo:hi]
        parts.append(_convert_number_below_1000(int(p), hi == length))
        lo = hi

    parts = ['zero'] * (len(UNITS) - len(parts)) + parts
    result_chunks = []
    for v, u in zip(parts, UNITS):
        if v != 'zero':
            # The ternary in the format below is to avoid having a dangling space
            # at the end of the result, since the last item of the UNITS list is
            # an empty string.
            result_chunks.append(f'{v}{' ' if u != '' else ''}{u}')

    return ', '.join(result_chunks) if len(result_chunks) != 0 else 'zero'


assert number_to_words(0)   == 'zero'
assert number_to_words(9)   == 'nine'
assert number_to_words(10)  == 'ten'
assert number_to_words(11)  == 'eleven'
assert number_to_words(21)  == 'twenty-one'
assert number_to_words(64)  == 'sixty-four'
assert number_to_words(410) == 'four hundred and ten'
assert number_to_words(122) == 'one hundred and twenty-two'
assert number_to_words(413) == 'four hundred and thirteen'
assert number_to_words(725) == 'seven hundred and twenty-five'
assert number_to_words(800) == 'eight hundred'
assert number_to_words(1_000)  == 'one thousand'
assert number_to_words(4_529)  == 'four thousand, five hundred and twenty-nine'
assert number_to_words(20_000)  == 'twenty thousand'
assert number_to_words(52_850)  == 'fifty-two thousand, eight hundred and fifty'
assert number_to_words(422_649) == 'four hundred twenty-two thousand, six hundred and forty-nine'
assert number_to_words(452_007_000_845_901) == 'four hundred fifty-two trillion, seven billion, eight hundred forty-five thousand, nine hundred and one'
assert number_to_words(1_000_000_000_000)   == 'one trillion'
