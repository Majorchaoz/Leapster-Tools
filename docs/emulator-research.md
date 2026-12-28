# Original Leapster emulator research

Source: https://github.com/mamedev/mame/blob/master/src/mame/leapfrog/leapster.cpp

Target: original Leapster (2003), ARCtangent A5 / ARCompact.
MAME marks this machine MACHINE_NOT_WORKING.

## Baseline firmware
Universal v1.5 (uni15), 155-10072-a.bin, 2097152 bytes.
CRC32 af05e5a0; SHA1 d4468d060543ba7e44785041093bc98bcd9afa07.
Use a lawfully obtained firmware dump; no proprietary binaries are included.

## Debugger experiment
Install MAME and supply the required firmware and NVRAM files.
Run:
    mame -verifyroms leapster
    mame leapster -bios uni15 -debug

No cartridge is required for this baseline experiment.
Record reset PC, instruction decoding and whether the firmware reaches its menu.
Inspect accesses to the cartridge presence register (0x01809004).
The driver maps BIOS at 0x00000000 and cartridge at 0x80000000.
Button input is mapped at 0x0180004c.

For later cartridge experiments, compare execution with and without an image.
Use debugger disassembly before selecting a standalone ARC decoder.
The MAME driver is not proof that physical hardware behaves identically.
No physical flashing until a verified recovery path exists.
