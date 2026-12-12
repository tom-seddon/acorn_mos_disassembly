**The refreshed MOS versions are experimental**

The refreshed versions of the MOS use the original Acorn code as a
starting point for new builds with bug fixes, performance improvements
and perhaps the odd new feature.

Goals for the refreshed versions, roughly in priority order:

1. fix any obvious MOS bugs: crash, hang, behaviour not matching
   documentation, stuff fixed in a later version, that sort of thing
2. retain compatibility with existing MOS versions
3. improve performance where possible
4. maybe add the occasional useful new user-facing quality-of-life
   feature

There are no plans to add new APIs.

# download and install

Get the latest version from this page:
https://github.com/tom-seddon/acorn_mos_refreshed/releases/latest

There are 3 builds available, with an alphabetic suffix (here
indicated by `r`) indicating the refreshed version:

* MOS 3.20r - for Master 128, based on MOS 3.20 with Terminal removed
* MOS 3.50r - for Master 128, based on MOS 3.50 with Terminal removed
* MOS 5.10r - for Master Compact (or Olivetti PC128S), based on MOS
  5.10

(For Master 128, you can use either MOS 3.20r or MOS 3.50r. For Master
Compact (or Olivetti PC128S), you need to use MOS 5.10r.)

Easiest way to install it is to use one of the prebuilt images
supplied in the zip, which comes with everything you need to get
started right away. See [the prebuilt versions notes](./prebuilt.md)
for the full list of prebuilt images and the specific ROMs they
contain.

# new features

This section only deals with visible stuff that doesn't behave as per
the original docs. For notes about bug fixes (bringing the code in
line with the docs), performance improvements (hopefully not changing
behaviour! Just quicker!), or other internal changes, please consult
the version history.

## y2k "compliance"

The RTC year is now always 20xx rather than 19xx.

## startup banner

The startup banner prints the MOS version (as reported by `*FX0`)
rather than a generic `Acorn MOS` (or similar).

## `*X` is gone

The mysterious MOS 3.xx `*X` command (["for internal use
only"](https://www.beebmaster.co.uk/AcornLetters/Acorn%2011th%20November%201991.html))
has been removed.

## safe mode

Use numpad `*`+BREAK to boot into safe mode: the OSCLI `*` prompt,
bypassing the configured language. Use this if you have problems with
the configured language ROM not starting properly.

In safe mode, the system will always start up with the ROM filing
system selected. If you'd like to use some other filing system, you'll
have to select it manually. You can use its `*` command, or hold down
its boot key and press BREAK. (The OSCLI `*` prompt will remain the
current language.)

## very safe mode

Use numpad `-`+BREAK (which counts as a hard BREAK, similar to a
CTRL+BREAK) to boot into very safe mode: the OSCLI `*` prompt, with
ROM FS selected, same as safe mode, but also ignoring all non-MOS
sideways ROMs, language ROMs and service ROMs alike. Use this if you
have problems too serious for ordinary safe mode!

You can't do much in very safe mode, but you can use `*ROMS`,
`*CONFIGURE` and `*UNPLUG`, hopefully letting you get things back into
a bootable state.

## `*ROMS` notes ignored ROMs

`*ROMS` will show a message `ignored` against non-unplugged ROMs that
being ignored due to having an incorrect entry in the ROM information
table.

Typical cases you'll see this:

- in very safe mode, which prints this to indicate that all ROMs are
  being ignored
- after using `*SRLOAD` to load a ROM in, but before pressing
  CTRL+BREAK to initialise it
- after using 3rd party tools designed for the B/B+ that temporarily
  disable ROMs by modifying the ROM information table

## power-on boot wait time

The MOS can be configured to delay for some number of seconds on
initial power up, to wait for hardware to become ready. (This is
intended for use with internal Raspberry Pi-based addons powered by
the Master's PSU, to accommodate the Pi bootup time.)

Use `*CONFIGURE WAIT <n>` to set this value. `<n>` is a value from 0
to 15 inclusive, approximately the number of seconds to wait for. The
required wait time depends on your setup, so you'll have to experiment
to find the right value.

While the wait is ongoing, the Caps Lock and Shift Lock LEDs will
flash.

This delay is intended to apply to power-on resets only, but please
note that it's not possible to detect this case perfectly. Software
can induce what appears to be a power-on reset, whether by accident or
design, and when that happens you'll see the delay too.

## power-on boot tube wait time (3.20/3.50 only)

The MOS can be configured to delay for up to some number of seconds on
initial power up, to wait for the 2nd processor to become ready. (This
is intended for use with a PiTube that's powered by the Master PSU, as
is the case if fitted internally, to accomodate the Pi bootup time.)

Use `*CONFIGURE TUBEWAIT <n>` to set this value. `<n>` is a value from
0 to 15 inclusive, approximately the maximum number of seconds to wait
for. The required wait time depends on your setup, so you'll have to
experiment to find the right value.

This setting is like `WAIT` in some respects:

- while the wait is ongoing, the Caps Lock and Shift Lock LEDs will
  flash
- the wait applies to power-on reset only (and see the caveats above)

This setting is unlike `WAIT` in other respects, which is why it's
separate:

- the specified time is a maximum; as soon as the 2nd processor
  becomes ready, it will be detected
- the timeout only applies if the `TUBE` option is set

If you have both `WAIT` and `TUBEWAIT` set: the `WAIT` delay comes
first. Then, if the `TUBE` option is set, any `TUBEWAIT` delay - which
may finish early, if the second processor becomes ready in time.
You'll have to experiment to find the best values for your setup.

## retain sideways RAM on power-on reset (3.50/5.10 only)

MOS 3.50/5.10 erase sideways RAM if it detects a power-on reset. This
is now configurable.

`*CONFIGURE SRWIPE` (shown as `SRAM Wipe` in the `*STATUS` output),
the default, will erase sideways RAM on a power-on reset. This is the
Acorn MOS 3.50/5.10 behaviour.

`*CONFIGURE NOSRWIPE` (shown as `No SRAM Wipe` in the `*STATUS`
output) will leave sideways RAM contents alone on a power-on reset -
the behaviour for Acorn MOS 3.20.

## workaround for MOS 3.50r issues with Z80 second processor

(This issue also affected original MOS 3.50.)

If using MOS 3.50r with a Z80 second processor, you'll probably find
the second processor gets stuck on boot. (MOS 3.20r is not affected.)
The workaround for this: `*CONFIGURE LANG 15`.

With ROM 15 as the language, and with no second processor or a 6502
second processor, you'll get the standard OSCLI prompt, allowing you
to reconfigure things.

## improved `*CONFIGURE` defaults (3.50/5.10 only)

The `*CONFIGURE` defaults (as applied if you power the machine on
while holding `R`) have been tweaked. The default settings now
include:

- `NOTUBE` (3.50 only) - since some 2nd processors aren't very useful
  without a boot disk
- `NODIR` - to avoid ADFS getting stuck on boot
- `DATA 5` - to match the OS 1.20 default of 8n1
- `BAUD 7` - 9600 baud

See the [full defaults listing](./config_defaults.md).

# other notes

- The new version number can be seen in the startup banner (if running
  without 2nd processor), or in response to `*FX0`, `*HELP`, or `*HELP
  MOS`
- [OSBYTE &81 machine detection](https://beebwiki.mdfs.net/OSBYTE_%2681)
  results are deliberately unchanged
- There will be no updates to MOS 4.00 for the Master ET
- There are no refreshed versions of MOS 5.11 or the Olivetti PC128S
  MOS planned, but any useful changes may make their way into MOS
  5.10r

# feedback

If you have any problems or find any bugs, please post in the StarDot
thread or open a GitHub issue.

StarDot thread for this project:
https://www.stardot.org.uk/forums/viewtopic.php?t=28879

GitHub issues for this project:
https://github.com/tom-seddon/acorn_mos_disassembly/issues

# version history

Version history is as follows, including the version currently in
development (which is not available from the GitHub releases page, but
can be built from the code in the repo if you want to try it).

All 3 variants are built from the same code, and are released
together, so the version numbers for all 3 variants stay in sync.

(Versions A, B and D aren't available from the GitHub releases page,
but you can build them yourself from the code in the repo if you
want.)

## H (under development)

* 3.50H, 5.10H: fix `*ROMS` producing bogus results (of one kind of
  another) if it encounters an EEPROM
* 5.10H: add `SRWIPE`/`NOSRWIPE` configuration options, so it's now
  the same as 3.50H
* 3.50H, 5.10H: improve configuration option defaults
* All: add `WAIT` configuration option, to accommodate hardware
  startup time
* 3.20H, 3.50H: remove on-screen display when using the `TUBEWAIT`
  configuration option. The state is now indicated by flashing Caps
  Lock/Shift Lock LEDs (it's a long story...)
* All: tweak some of the `*STATUS` wording to save a few bytes
* All: fix possible startup issues if startup memory clear (due to
  power-on reset or `*FX200 2`) is interrupted by pressing BREAK

## G

* All: fix `*ROMS` displaying spurious `Ignored` (particularly likely
  in Mode 7) for banks corresponding to unoccupied sockets or
  cartridge ports
* All: add language entry point for ROM 15, now always a non-HI 6502
  ROM, that will enter the `*` prompt on the host CPU or 6502 second
  processor. (Mainly relevant if using MOS 3.50G with Z80 second
  processor: `*CONFIGURE LANG 15` is a viable workaround for its
  incompatibility with HI ROMs)
* All: fix `VDU2` failing to enable printer

## F

* All: remove [mystery write to
  $fe8e](https://stardot.org.uk/forums/viewtopic.php?p=328986&hilit=fe8e#p328986)
  on startup
* All: add new * (numpad)+BREAK safe mode shortcut
* All: add new - (numpad)+BREAK very safe mode shortcut 
* All: `*ROMS` notes with `ignored` ROMs that are being ignored
  because their entries in the ROMs table have been removed
* 3.20F, 3.50F: reduce amount of zero page used by Tube host code, so
  it now uses no more than the Acorn MOS did
* 3.50F: further slightly improve relocated language ROM Tube transfer
  speed
* 3.20F: bring in more of the MOS 3.50 code shuffling so the versions
  are more similar internally
* 3.20F, 3.50F: add Tube power-on boot delay to accommodate slower
  PiTube startup time
* 3.50F: add `SRWIPE`/`NOSRWIPE` configuration options
* 3.50F: add experimental mitigations for EEPROMs that become
  unresponsive when written to
* All: fix `*CONFIGURE` help output, now showing the actual terms to
  use rather than the friendlier names printed by `*STATUS`
  
## E

No code changes, but prebuilt full MegaROM images are now included in
the zip file.

## D

* All: print version number in startup banner instead of `Acorn MOS`
* All: improve OSWRCH speed when printing text at text cursor
* 3.20D: bring in some of the MOS 3.50 code shuffling to free up space
  for future improvements 
* 3.50D: further improve relocated language ROM Tube transfer speed
* 3.50D: fix text printing speed in modes 1/5, which was previously
  needlessly a bit slower than in MOS 3.20

## C

There is no version C, to avoid confusion with MOS I5.10C, used for
the Olivetti PC 128 S.

## B

* 3.20B, 3.50B: RTC year is assumed to be 20xx not 19xx
* 3.20B, 3.50B: remove built-in `*X` command
* 3.50B: fix handling of missing language ROM Tube relocation bitmaps
* 3.50B: improve language ROM Tube transfer speed

## A

* 3.20A, 5.10A: fix OSBYTE &6B behaviour
