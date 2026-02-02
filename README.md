# Morse Code Decoder (Advanced)

This repository contains my Python solution for decoding a wired telegraph bitstream
(0s and 1s) into Morse code symbols, then converting them into human-readable text.

## Overview
The decoding process works in two stages:
1. Converting the raw bitstream into Morse symbols (`.` and `-`) with proper spacing.
2. Translating the Morse symbols into text using a Morse lookup table.

The transmission rate is inferred automatically by computing the greatest common divisor (GCD)
of all signal run lengths.

## Project Structure
- `morse_decoder.py`: Core decoding logic.
- `morse_table.py`: Morse code lookup table (included to allow local execution outside Codewars).
- `demo.py`: Simple runnable example demonstrating the full decoding flow.

## How It Works
- Leading and trailing zeros are ignored as signal noise.
- The bitstream is grouped into consecutive runs of `1`s and `0`s.
- Each run length is mapped to dots, dashes, or gaps according to the Morse timing rules.

## Run Locally
```bash
python3 demo.py