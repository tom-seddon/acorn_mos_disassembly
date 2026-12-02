New versions of Acorn MOS for Acorn's 8-bit Master series and
derivatives, and a commented MOS disassembly.

# new versions of the MOS

[The refresh versions of MOS 3.20, MOS 3.50 and MOS
5.10](./docs/refresh.md) cover Master 128, Master Compact and Olivetti
PC128S. They include bug fixes, performance improvements and new
features. These can be used in an emulator, or programmed into a EPROM
(or similar) and used in real hardware.

**These versions of the MOS are experimental.** I do use these in my
own Master 128, as do others - but, should you actually use your 8-bit
1980s Acorn computer for anything really important, please proceed
with appropriate caution.

[MOS 3.20(NT) and MOS 3.50(NT)](./docs/NT.md), for Master 128 only,
have had the bare minimum of changes required to remove the Terminal
ROM, allowing the MOS code to be contained entirely in ROM 15 and the
OS area. All existing OS behaviour is (hopefully) maintained, but
creation of new MegaROM images is much simplified.

For any feedback or suggestions, please post in [the stardot
thread](https://www.stardot.org.uk/forums/viewtopic.php?t=28879) or
[add a GitHub
issue](https://github.com/tom-seddon/acorn_mos_disassembly/issues).

# MOS disassembly

**This project is a work in progress.**

The code covers 6 released versions for Acorn systems, 3 released
versions for non-Acorn systems, and 1 unreleased version for Acorn
systems. For more details, see
[the versions list](./docs/versions.md).

Prebuilt listing files are available from the latest release page:
https://github.com/tom-seddon/acorn_mos_disassembly/releases/latest -
download the -lst zip.

I also occasionally upload updated copies to GitHub:
https://github.com/tom-seddon/acorn_mos_disassembly/tree/master/dist
(the files there may be outdated as this step is not automated).

Alternatively, you can create them yourself, following
[the building instructions](./docs/build.md).

[Some notes about the listing files](./docs/lst.md).

The goals of the disassembly are:

1. Produce a useful listing file from the assembler, that's got all
   addresses and bytes listed, and enough comments that you can follow
   along
   
2. Rationalize the (currently numerous) version checks in the code;
   initially added as needed to make all the versions build from the
   same source, ultimately they should be mostly replaced by feature
   flags, each version then choosing its own set
   
3. Produce source files that are actually modifiable, with all label
   references and data-dependent constants located, and current
   assumptions documented with error or warning directives,
   facilitating addition or removal of code

# history/contributors

The starting point was J. G. Harston's MOS 3.20 disassembly here:
http://mdfs.net/Info/Comp/Acorn/Source/MOS.htm - this provided
comments for several sections, identified many of the tables, and
convinced me that this sort of project might actually be feasible.

https://tobylobster.github.io/mos/ has provided most comments and
symbol names for the bits that haven't changed (or haven't changed
much) since OS 1.20.

https://tobylobster.github.io/GXR-pages/index.html has provided symbol
names for some of the bits similar to the the GXR ROM.

Robert Smallshire investigated the Master Compact joystick handling,
documented here:
https://blog.smallshire.no/blog/compact-joystick/acorn-bbc-master-compact-joystick/

# the other MOS parts?

As well as the MOS code, the Master series ROMs usually included some
additional software. [Disassemblies or source code available for some
versions of some of these](./docs/other-parts.md).
