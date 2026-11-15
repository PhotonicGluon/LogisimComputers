// Program that outputs the values of `x+1`, `x+2`, ...
LD  14          // "Loop"; load 1 into accumulator...
ADD 15          // ... increment `x` by that and save to accumulator...
ST  15          // ...and store it back into `x`
BC  6           // Branch to "Exit" if `x` overflows
OUT             // Output `x`
J   0           // Jump to "Loop"
HLT             // Halt program







#1
#250            // Initial value of `x`