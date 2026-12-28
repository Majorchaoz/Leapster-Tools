# Cartridge-free programmer mode

Community source: https://tcrf.tiago.zip/wiki/Leapster

Original model: hold Home + Volume Up + B while powering on.
Later models may use Hint instead of B.
In diagnostics hold Hint + Left + A + B to enter Super Duper Programmer Mode.

Record firmware version, build date, creator, BaseROM information and RIB
information if available. Photograph each screen. Do not change settings.
The RIB display is not established to export a binary or execute custom code.

MAME reference: https://github.com/mamedev/mame/blob/master/src/mame/leapfrog/leapster.cpp
Active-low button masks: Home 0x20000000, Volume Up 0x00010000,
B 0x00002000, Hint 0x10000000, Left 0x00000200, A 0x00004000.
Combined masks: diagnostics 0x20012000; programmer 0x10006200.
These are emulator research values, not confirmed firmware comparison constants.

Next: trace button register reads at 0x0180004c and locate diagnostic dispatch
in a lawfully obtained BIOS. No exploit or firmware write path established.
