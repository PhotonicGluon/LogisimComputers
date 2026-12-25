# LogiCom-1

<p align="center">
  <img src="./gallery/logicom1_fibonacci.gif" alt="Fibonacci Program Running on LogiCom-1">
  <em>An 8-bit computer in LogiSim-Evolution.</em>
</p>

## Schematic

![LogiCom-1 Schematic](./gallery/logicom1_schematic.png)

## Usage

### Writing A Program

Refer to the [instruction set](#instruction-set) to write your assembly program.
- Maximum of 16 lines of either data or instructions.
    - Lines that consist of a comment that comes *before* any instruction are not counted.
- Immediates can only be:
  - **Unsigned**: 0 to 15 (inclusive)
  - **Signed**: -8 to 7 (inclusive)
- 'Raw' data values must start with a octothorpe (`#`) followed by the value, which can only be:
  - **Unsigned**: 0 to 255 (inclusive)
  - **Signed**: -128 to 127 (inclusive)

Refer to the [sample programs](./programs) for some examples.

### Assembling the Program

Using Python 3, run:

```bash
python3 assembler.py <path to .asm file> <output path>
```

For example, to assemble `fibonacci.asm` in the `programs` directory:

```bash
python3 assembler.py programs/fibonacci.asm binaries/fibonacci.bin
```

### Loading a Program

Open [`LogiCom1.circ`](./LogiCom1.circ) in LogiSim-Evolution v5.1.0. Then:

1. Within the `main` circuit, scroll to the right until you see the `ProgrammingMode` toggle. 
2. Right-click the ROM component below `ProgrammingMode` and select "Load Image...", then select the assembled `.bin` file.
3. Using the pointer tool, click on `ProgrammingMode` to change it to a 1.
4. Press the `ProgrammingModePulse` button **exactly 16 times**. The grey box within the ROM should cycle through all 16 values and *end back on the first value*.
5. Click on `ProgrammingMode` to change it back to a 0.

### Running a Program

1. Click on `Clear`.
2. Click on the play button to start the simulation.

### Resetting

1. Click on `Clear` and `Clear_RAM`.
2. [Load a new program](#loading-a-program).

---

## Instruction Format

A LogiCom-1 instruction consists of an **opcode** and one **operand**, and its format is as follows:

```
+---------+---------+
| opcode  | operand |
+---------+---------+
 7       4 3       0
```
- The 4 most significant bits (i.e., bits 7 to 4) comprise the opcode.
- The 4 least significant bits (i.e., bits 3 to 0) comprise the operand.

## Instruction Set

The following is the LogiCom-1 instruction set. The opcode is provided in little-endian. `op` refers to the operand. `M` refers to memory.

| **Opcode** (Binary/Hex) | **Name** | **Mnemonic** | **Operation** | **Description** |
|---|---|---|---|---|
| `0000`/`0` | No Operation | `NOP` | NA | No Operation |
| `0001`/`1` | Load | `LD` | `A = M[op]` | Load contents of memory at address `op` into Accumulator |
| `0010`/`2` | Load Immediate | `LDI` | `A = op` | Load `op` into Accumulator |
| `0011`/`3` | Store | `ST` | `M[op] = A` | Store contents of Accumulator into memory at address `op` |
| `0100`/`4` | Add | `ADD` | `A = A + M[op]` | Increment Accumulator by contents of memory at address `op` |
| `0101`/`5` | Subtract | `SUB` | `A = A - M[op]` | Decrement Accumulator by contents of memory at address `op` |
| `0110`/`6` | Jump | `J` | `PC = op` | Continue program execution at address `op` |
| `0111`/`7` | Branch On Carry | `BC` | `if (CF) PC = op` | Continue program execution at address `op` if carry flag is set |
| `1000`/`8` | Branch On Not Carry | `BNC` | `if (!CF) PC = op` | Continue program execution at address `op` if carry flag is unset |
| `1001`/`9` | Branch On Zero | `BZ` | `if (A == 0) PC = op` | Continue program execution at address `op` if Accumulator is zero (i.e., zero flag is set) |
| `1010`/`A` | Branch On Not Zero | `BNZ` | `if (A != 0) PC = op` | Continue program execution at address `op` if Accumulator is not zero (i.e., zero flag is unset) |
| `1011`/`B` |  |  |  |  |
| `1100`/`C` |  |  |  |  |
| `1101`/`D` |  |  |  |  |
| `1110`/`E` | Output | `OUT` | NA | Output contents of Accumulator |
| `1111`/`F` | Halt | `HLT` | NA | Halt; stop processing data |