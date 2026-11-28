#!/usr/bin/env python3
"""Random alien name generator."""

import random
import sys

WORDFORMS = [
    "v", "cv", "vc", "cvc", "Cv", "vC", "cvC", "CvC", "Cvc", "vcv",
    "vcvc", "cvcvc", "cvcv", "vCvc", "vCvC", "Cvcvc", "CvCv", "CvCvC", "Cvcv",
    "CvcvC", "V", "cV", "Vc", "cVc", "CV", "VC", "CVC", "CVc", "VCv", "Vcv",
    "VcV", "vCvCv", "cVcV", "Vcvc", "VcVc", "CVcvc", "CVcVc", "CvcVc", "CVcv",
    "CvcV",
]

VOWELS = ["a", "e", "i", "o", "u", "y"]

CONSONANTS = [
    "b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p",
    "r", "s", "t", "v", "w", "x", "z",
]

DOUBLE_CONSONANTS = [
    "bh", "bl", "br", "ch", "ck", "cl", "cr", "cs",
    "ct", "dd", "dh", "dl", "dr", "dt", "fh", "fl", "fr", "ft", "ff", "gg", "gh",
    "gl", "gn", "gr", "gw", "hk", "hm", "hn", "hz", "lt", "lp", "ld", "lf", "lz",
    "ll", "mm", "mn", "nt", "nz", "pr", "pt", "ph", "pl", "pp", "qu", "rr", "rt",
    "rp", "rs", "rh", "rl", "rm", "rn", "sw", "sr", "st", "sp", "ss", "sh", "sk",
    "sl", "sm", "sn", "sc", "tr", "tt", "ts", "th", "vl", "ww", "wr", "wh", "xx",
    "xt", "zr", "zh", "zz",
]

DOUBLE_VOWELS = [
    "aa", "ee", "ea", "eu", "ey", "ii", "io", "iu", "oa", "oe",
    "oi", "oo", "ou", "oy", "ua", "ui", "uu", "uy", "ya", "yo", "yu", "yy",
]

# Maps each word-form symbol to the pool it draws from
POOLS = {
    "c": CONSONANTS,
    "C": DOUBLE_CONSONANTS,
    "v": VOWELS,
    "V": DOUBLE_VOWELS,
}


def generate_word():
    wordform = random.choice(WORDFORMS)
    return "".join(random.choice(POOLS[symbol]) for symbol in wordform)


def main():
    howmany = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(f"Generating {howmany} alien words.")
    print(" ".join(generate_word() for _ in range(howmany)))


if __name__ == "__main__":
    main()