#!/usr/bin/env python3

from dataclasses import dataclass

# ROM stuff
ROM_FILE = "instruction_decoder_ROM.bin"
ROM_SIZE = 512


def write_rom(rom_data: list[int]) -> None:
    assert len(rom_data) == ROM_SIZE

    with open(ROM_FILE, "w") as f:
        f.write("v3.0 hex words addressed")
        for i in range(ROM_SIZE):
            if i % 16 == 0:
                f.write("\n")
                f.write(f"{i:03x}: ")
            else:
                f.write(" ")
        
            short = rom_data[i]
            assert short.bit_length() <= 16, f"Data at index {i} (0x{short:x}) cannot be stored in ROM"
            f.write(f"{rom_data[i]:04x}")

        f.write("\n")


# Microcodes
HLT   = 0b10000000_00000000
MI    = 0b01000000_00000000
RI    = 0b00100000_00000000
RO    = 0b00010000_00000000
II    = 0b00001000_00000000
IO    = 0b00000100_00000000
AI    = 0b00000010_00000000
AO    = 0b00000001_00000000
SUM_O = 0b00000000_10000000
SUB   = 0b00000000_01000000
BI    = 0b00000000_00100000
OI    = 0b00000000_00010000
CE    = 0b00000000_00001000
CO    = 0b00000000_00000100
J     = 0b00000000_00000010
FI    = 0b00000000_00000001

# Instructions
@dataclass
class Instruction:
    name: str
    opcode: int
    cf: bool | None
    zf: bool | None
    microinstructions: list[int]

    @property
    def cf_set(self) -> set[int]:
        if self.cf is None:
            return {0, 1}
        return {int(self.cf)}

    @property
    def zf_set(self) -> set[int]:
        if self.zf is None:
            return {0, 1}
        return {int(self.zf)}


FETCH = [
    CO|MI,
    RO|II|CE
]

INSTRUCTIONS: list[Instruction] = [
    Instruction("NOP",            0b0000, None,  None,  FETCH),
    Instruction("LD",             0b0001, None,  None,  FETCH + [IO|MI, RO|AI]),
    Instruction("LDI",            0b0010, None,  None,  FETCH + [AO|BI, SUB|SUM_O|AI, IO|AI]),
    Instruction("ST",             0b0011, None,  None,  FETCH + [IO|MI, AO|RI]),
    Instruction("ADD",            0b0100, None,  None,  FETCH + [IO|MI, RO|BI, SUM_O|AI|FI]),
    Instruction("SUB",            0b0101, None,  None,  FETCH + [IO|MI, RO|BI, SUB|SUM_O|AI|FI]),
    Instruction("J",              0b0110, None,  None,  FETCH + [IO|J]),
    Instruction("BC - CF unset",  0b0111, False, None,  FETCH),
    Instruction("BC - CF set",    0b0111, True,  None,  FETCH + [IO|J]),
    Instruction("BNC - CF unset", 0b1000, False, None,  FETCH + [IO|J]),
    Instruction("BNC - CF set",   0b1000, True,  None,  FETCH),
    Instruction("BZ - ZF unset",  0b1001, None,  False, FETCH),
    Instruction("BZ - ZF set",    0b1001, None,  True,  FETCH + [IO|J]),
    Instruction("BNZ - ZF unset", 0b1010, None,  False, FETCH + [IO|J]),
    Instruction("BNZ - ZF set",   0b1010, None,  True,  FETCH),
    Instruction("OUT",            0b1110, None,  None,  FETCH + [AO|OI]),
    Instruction("HLT",            0b1111, None,  None,  FETCH + [HLT]),
]


def process_instructions() -> list[int]:
    rom_data = [0] * ROM_SIZE

    max_microinstructions = 0
    for instruction in INSTRUCTIONS:
        for cf in instruction.cf_set:
            for zf in instruction.zf_set:
                base_addr = instruction.opcode << 5 | cf << 4 | zf << 3

                num_microinstructions = len(instruction.microinstructions)
                for i, microinstruction in enumerate(instruction.microinstructions):
                    addr = base_addr + i
                    rom_data[addr] = microinstruction

                max_microinstructions = max(num_microinstructions, max_microinstructions)

    print(f"Early fetch possible after {max_microinstructions} microinstructions")
    return rom_data


# Main code
if __name__ == "__main__":
    rom_data = process_instructions()
    write_rom(rom_data)
