# pyright: reportUndefinedVariable=false
# serial_in_callbacks.py - the Callbacks DAT for a Serial DAT in TouchDesigner.
#
# The Arduino sends lines like "D,87" (distance in cm) and "P,512" (potentiometer).
# This script copies those numbers into a Constant CHOP called sensor_values, so the
# rest of your network can use them like any other channel.
#
# Setup (demo/README.md, Part E):
#   1. Add a Constant CHOP called sensor_values with two channels:
#        Name: distance   Value: 0
#        Name: pot        Value: 0
#   2. On the Serial DAT: set Row/Callback Format to "One Per Line".
#      Its Callbacks DAT parameter points to a DAT (usually serial1_callbacks); on that
#      DAT's File page, set File -> scripts/serial_in_callbacks.py and Sync to File -> On.
#
# If TouchDesigner says a parameter doesn't exist, hover over the parameter in the
# Constant CHOP: the tooltip shows its real Python name. Change SLOTS below to match.

SENSOR_CHOP = "sensor_values"
FAR_AWAY_CM = 400.0  # what to store when the distance sensor sees nothing (it sends -1)

# protocol key -> the Constant CHOP parameter that holds that value
SLOTS = {
    "D": "const0value",   # first channel:  distance
    "P": "const1value",   # second channel: pot
}


def onReceive(dat, rowIndex, message, bytes):
    key, comma, value = message.strip().partition(",")
    if not comma or key not in SLOTS:
        return  # e.g. "READY" when the Arduino starts
    try:
        number = float(value)
    except ValueError:
        return
    if key == "D" and number < 0:
        number = FAR_AWAY_CM  # -1 means "nothing in range": treat it as far away, not as 0 cm
    chop = op(SENSOR_CHOP)
    if chop is not None:
        setattr(chop.par, SLOTS[key], number)
    return
