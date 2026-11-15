// Source: Ben Eater, from https://youtu.be/Zg1NdPKoosU?t=2414
LD  14      // "Start"; load `x` into accumulator
SUB 12      // Decrement `x` by 1
BC  6       // Branch to "Continue" if carry flag is set, i.e. if `x` is nonzero
LD  13      // Load product...
OUT         // ...and output it...
HLT         // ...then stop
ST  14      // "Continue"; store new `x` back
LD  13      // Load current product into accumulator...
ADD 15      // ...and add `y` to that...
ST  13      // ...then update that product
J   0       // Jump to "Start"

#1          // Constant value 1
#0          // Product gets stored here
#3          // First number to multiply by, `x`
#5          // Second number to multiply by, `y`
