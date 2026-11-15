// Source: Ben Eater, from https://youtu.be/a73ZXDJtU48?t=48
LDI 1       // "Start"; initialize `y = 1`...
ST  14      // ...and store `y` back into memory
LDI 0       // Initialize `x = 0`
OUT         // "Loop"; output to display
ADD 14      // Compute `x + y`...
ST  15      // ...and store it as `z = x + y`
LD  14      // Obtain `y`...
ST  13      // ...and store it as the new `x` value
LD  15      // Obtain `z`...
ST  14      // ...and store it as the new `y` value
LD  13      // Load the new `x` value (which is the current `y` value)
BC  0       // Branch to "Start" if carry is set; i.e. if `x` is above 255
J   3       // Jump to "Loop"
// Location for `x`
// Location for `y`
// Location for `z`
