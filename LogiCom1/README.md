# LogiCom-1

An 8-bit computer in LogiSim.

## Instruction Set

A LogiCom-1 instruction comprises 8 bits, with the most significant 4 bits (in little-endian) `0bOOOO` being the opcode and the the least significant 4 bits `0bDDDD` being the data bits.

The instructions' mnemonics and opcodes are:
- **`NOP`** (`0b0000` = `0x0`): No operation
- **`LDA`** (`0b0001` = `0x1`): Load contents at memory address `0bDDDD` into Accumulator
- **`ADD`** (`0b0010` = `0x2`): Add contents at memory address `0bDDDD` to Accumulator and store in Accumulator
- **`SUB`** (`0b0011` = `0x3`): Subtract contents at memory address `0bDDDD` from Accumulator and store in Accumulator
- **`OUT`** (`0b1110` = `0xE`): Transfer Accumulator contents to Output Register
- **`HLT`** (`0b1111` = `0xF`): Halt; stop processing data
