# pyright: reportUndefinedVariable=false
# chopexec_template.py - template for a CHOP Execute DAT (copy, rename, fill in).
#
# A CHOP Execute DAT watches a CHOP and runs one of these functions when a
# channel changes. Switch the matching trigger On in the DAT's parameters:
#   Off to On / While On / On to Off / While Off / Value Change.
# "On" means the value is above 0.
#
# Every function receives:
#   channel      the Channel object (channel.name, channel.owner = the CHOP)
#   sampleIndex  which sample changed (usually 0)
#   val          the new value
#   prev         the previous value
#
# Link this file to the DAT: File page -> File = path to this file, Sync to File = On.


def onOffToOn(channel, sampleIndex, val, prev):
    # Fires once when a channel goes from 0 to above 0: great for triggers and cues.
    # Example: op("cue_switch").par.index = (op("cue_switch").par.index + 1) % 3
    return


def whileOn(channel, sampleIndex, val, prev):
    # Fires every frame while the channel is above 0. Use sparingly - it runs a lot.
    return


def onOnToOff(channel, sampleIndex, val, prev):
    return


def whileOff(channel, sampleIndex, val, prev):
    return


def onValueChange(channel, sampleIndex, val, prev):
    # Fires whenever the value changes at all. Example:
    # debug(f"{channel.name} changed from {prev:.2f} to {val:.2f}")
    return
