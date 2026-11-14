#!/usr/bin/env python3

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
INSTRUCTIONS = {
    # NOP
    0b0000: [CO|MI, RO|II|CE, 0,     0,     0,            0, 0, 0],
    # LD
    0b0001: [CO|MI, RO|II|CE, IO|MI, RO|AI, 0,            0, 0, 0],
    # ADD
    0b0100: [CO|MI, RO|II|CE, IO|MI, RO|BI, SUM_O|AI,     0, 0, 0],
    # SUB
    0b0101: [CO|MI, RO|II|CE, IO|MI, RO|BI, SUB|SUM_O|AI, 0, 0, 0],
    # OUT
    0b1110: [CO|MI, RO|II|CE, AO|OI, 0,     0,            0, 0, 0],
    # HLT
    0b1111: [CO|MI, RO|II|CE, HLT,   0,     0,            0, 0, 0],
}


def process_instructions() -> list[int]:
    rom_data = [0] * ROM_SIZE

    for opcode, microinstructions in INSTRUCTIONS.items():
        # TODO: Handle CF and ZF
        base_addr = opcode << 5
        for i, microinstruction in enumerate(microinstructions):
            addr = base_addr + i
            rom_data[addr] = microinstruction

    return rom_data


# Main code
if __name__ == "__main__":
    rom_data = process_instructions()
    write_rom(rom_data)
