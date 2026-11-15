# LogiCom-1

An 8-bit computer in LogiSim.

## Instruction Format

A LogiCom-1 instruction consists of an **opcode** and one **operand**. The instruction is written in *little-endian* and its format is as follows:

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