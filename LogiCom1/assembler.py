#!/usr/bin/env python3

import os
import re
import sys

INSTRUCTION_SET = [
    "NOP",
    "LD",
    "LDI",
    "ST",
    "ADD",
    "SUB",
    "J",
    "BC",
    "BNC",
    "BZ",
    "BNZ",
    None,
    None,
    None,
    "OUT",
    "HLT",
]

COMMENT_TOKEN = "//"
DATA_TOKEN = "#"


def read_assembly(asm_file: os.PathLike[str]) -> list[str]:
    with open(asm_file) as f:
        asm = f.read().rstrip("\n").strip(" ").splitlines()  # Removes trailing newline, if present
    
    return asm + [""] * (16 - len(asm))


def validate_data(data: str, n_bits: int) -> int:
    try:
        data = int(data)
    except ValueError as e:
        raise ValueError(f"'{data}' not regonised") from e

    if data < 0:
        data = (1 << n_bits) + data  # Convert to unsigned

    if not (0 <= data < (1 << n_bits)):
        raise ValueError(f"'{data}' is too big to fit into {n_bits} bits") from e

    return data


def assemble(asm: list[str]) -> bytes:
    output = []
    for i, line in enumerate(asm, start=0):
        line = re.sub(f"{COMMENT_TOKEN}(?:.+)?", "", line).strip()  # Remove comments

        if line == "":
            if len(output) != 0:  # Skip any leading empty lines
                output.append(0)  # Nullbyte
            continue

        if line.startswith(DATA_TOKEN):
            data = line.strip(DATA_TOKEN)
            try:
                data = validate_data(data, 8)
            except ValueError as e:
                raise ValueError(f"Data at address {i} is invalid: {e}")
            
            output.append(data)
            continue

        # Otherwise, it is an instruction
        parts = line.split()
        instr = parts[0].upper()
        try:
            opcode = INSTRUCTION_SET.index(instr)
        except ValueError as e:
            raise ValueError(f"Assembly at address {i} is invalid: instruction '{instr}' not recognised") from e
        operand = parts[1] if len(parts) == 2 else "0"
        try:
            operand = validate_data(operand, 4)
        except ValueError as e:
            raise ValueError(f"Assembly at address {i} is invalid: associated data {e}")

        output.append((opcode << 4) + operand)

    if len(output) > 16:
        raise ValueError(f"Assembly has too many lines (maximum 16, found {len(output)})")

    return b"".join([x.to_bytes(1, "big") for x in output])
           


def write_to_file(filepath: os.PathLike[str], data: bytes) -> str:
    with open(filepath, "w") as f:
        f.write("v3.0 hex words plain\n")
        f.write(" ".join([f"{byte:02X}" for byte in data]) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Error: incorrect number of arguments")
        print(f"Usage: {sys.argv[0]} <path to assembly program> <path to output>")
        exit(1)

    asm_file = sys.argv[1]
    if not os.path.isfile(asm_file):
        print(f"Error: no file found at '{asm_file}'")
        exit(1)

    try:
        asm = read_assembly(asm_file)
        data = assemble(asm)
    except ValueError as e:
        print(f"Error: {e}")
        exit(1)

    write_to_file(sys.argv[2], data)
