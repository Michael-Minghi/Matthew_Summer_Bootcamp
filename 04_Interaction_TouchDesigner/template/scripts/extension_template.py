# pyright: reportUndefinedVariable=false
# extension_template.py - a TouchDesigner "extension": a Python class attached to a component.
#
# This is where your 01_Python object-oriented skills pay off inside TouchDesigner.
# An extension turns a Base COMP into an object with its own methods and memory,
# e.g. a "Show" component with GoTo(cue), Next() and Reset().
#
# Setup:
#   1. Inside a Base COMP, add a Text DAT; link it to this file (File page, Sync to File = On).
#   2. On the Base COMP's Extensions page:
#        Extension Object 1 ->  op('./text1').module.ShowExt(me)
#        Promote Extension 1 -> On
#      then press "Re-Init Extensions".
#   3. From anywhere: op('/project1/show').Next()   (promoted methods start with a capital letter)


class ShowExt:
    """A tiny cue list: each cue is a scene number for a Switch TOP inside this component."""

    def __init__(self, ownerComp):
        self.ownerComp = ownerComp      # the Base COMP this extension belongs to
        self.cues = [0, 1, 2]           # TODO: your scenes, in show order
        self.position = 0

    def GoTo(self, position):
        """Jump to a cue (capitalised = promoted, callable from outside)."""
        self.position = max(0, min(len(self.cues) - 1, int(position)))
        switch = self.ownerComp.op("scene_switch")   # a Switch TOP inside the component
        if switch is not None:
            switch.par.index = self.cues[self.position]
        debug(f"cue {self.position} -> scene {self.cues[self.position]}")

    def Next(self):
        self.GoTo(self.position + 1)

    def Reset(self):
        self.GoTo(0)
