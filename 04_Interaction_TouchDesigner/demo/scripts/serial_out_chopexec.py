# pyright: reportUndefinedVariable=false
# serial_out_chopexec.py - for a CHOP Execute DAT in TouchDesigner.
#
# Sends values to the Arduino whenever they change, using the bootcamp serial
# protocol (one line per message, KEY,VALUE):
#     channel "led"    0..1  ->  "L,0" .. "L,255"   (LED brightness)
#     channel "servo"  0..1  ->  "S,0" .. "S,180"   (servo angle)
#
# Setup (demo/README.md, Part D):
#   1. Add a CHOP Execute DAT. On its parameters:
#        CHOP         -> null_to_arduino   (a Null CHOP with channels named led and/or servo)
#        Value Change -> On   (all the other triggers Off)
#   2. On its File page: File -> scripts/serial_out_chopexec.py, Sync to File -> On.
#      Now edit this file in VS Code: TouchDesigner reloads it when you save.
#   3. Make sure a Serial DAT called serial1 exists, with the Arduino's port and
#      Baud Rate 115200, and Active On.
#
# op(), me and the CHOP/DAT classes only exist inside TouchDesigner, which is
# why VS Code may underline them. That's expected.

SERIAL_DAT = "serial1"


def send(key, value, low, high):
    """Scale a 0..1 value to low..high and send it as KEY,VALUE."""
    serial = op(SERIAL_DAT)
    if serial is None or not serial.par.active.eval():
        return
    number = int(round(low + max(0.0, min(1.0, value)) * (high - low)))
    serial.send(f"{key},{number}", terminator="\n")


def onValueChange(channel, sampleIndex, val, prev):
    if channel.name == "led":
        send("L", val, 0, 255)
    elif channel.name == "servo":
        send("S", val, 0, 180)
    return


# The CHOP Execute DAT can also call these. They're switched off in step 1,
# but they must exist in case you switch one on.
def onOffToOn(channel, sampleIndex, val, prev):
    return


def whileOn(channel, sampleIndex, val, prev):
    return


def onOnToOff(channel, sampleIndex, val, prev):
    return


def whileOff(channel, sampleIndex, val, prev):
    return
