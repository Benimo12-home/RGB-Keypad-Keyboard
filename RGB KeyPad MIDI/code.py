import usb_hid
import usb_midi

#exec(open("/examples/rainbow.py").read())
def hid (mode):
    if mode == 5 or mode == "simple":
        exec(open("/examples/hid-keys-simple.py").read())
    elif mode == 6 or mode == "advanced":
        exec(open("/examples/hid-keys-advanced.py").read())
    elif mode == 7 or mode == "fifteen layers":
        exec(open("/examples/hid-keypad-fifteen-layers.py").read())
        
def midi (mode):
    if mode == 8 or mode == "arp":
        exec(open("/examples/midi-arp.py").read())
    elif mode == 9 or mode == "keys":
        exec(open("/examples/midi-keys.py").read())
    elif mode == 10 or mode == "sequencer":
        exec(open("/examples/midi-sequencer.py").read())

def mode (gear):
    if gear == 1 or gear == "react":
        exec(open("/examples/reactive-press.py").read())
    elif gear == 2 or gear == "picker":
        exec(open("/examples/colour-picker.py").read())
    elif gear == 3 or gear == "decorator test":
        exec(open("/examples/decorator-key-test.py").read())
    elif gear == 4 or gear == "decorators":
        exec(open("/examples/decorators.py").read())
    elif gear >= 5 and gear <=7:
        hid(gear)
    elif gear >= 8 and gear <= 10:
        midi(gear)
        
def switch (mod):
    if mod <= 0 or mod == "rainbow":
        exec(open("/examples/rainbow.py").read())
    elif mod >= 1:
        mode(mod)
        
def interaction (hid_devices, midi_devices):
    if len(hid_devices) <= 0 and len(midi_devices) <= 0:
        switch(1)
    elif len(midi_devices) >= 0 and len(hid_devices) <= 0:
        midi_interaction(midi_devices)
    elif len(midi_devices) >= 0 and len(hid_devices) >= 0:
        switch(10)
    elif len(midi_devices) <= 0 and len(hid_devices) >= 0:
        hidi_interaction(hid_devices)
    else:
        switch(0)

def hid_interaction(hid_devices):
    if len(hid_devices) <= 0:
        hid_devices = None
    elif len(hid_devices) == 1:
        switch(7)
    elif len(hid_devices) == 2:
        switch(6)
    elif len(hid_devices) >= 3:
        switch(5)

def midi_interaction(midi_ports):
    if len(midi_ports) <= 0:
        midi_ports = None
    elif len(midi_ports) == 1:
        switch(9)
    elif len(midi_ports) == 2:
        switch(8)
    elif len(midi_ports) >= 3:
        switch(10)

while True:
    hid_devices = usb_hid.devices
    midi_devices = usb_midi.ports
    for port in midi_devices:
        print(port)
    for device in hid_devices:
        print(device)
    interaction(hid_devices, midi_devices)