#!/usr/bin/env python3
"""Presses a key chord through /dev/uinput (a virtual keyboard the compositor takes as real input).

usage: ukey.py KEY [KEY...] [--hold SECONDS]   e.g. ukey.py LEFTCTRL LEFTALT LEFTSHIFT V
"""
import fcntl, os, struct, sys, time

CODES = {"ESC": 1, "LEFTCTRL": 29, "LEFTSHIFT": 42, "LEFTALT": 56, "SPACE": 57, "V": 47, "M": 50, "F": 33, "A": 30,
         "LEFTMETA": 125, "ENTER": 28}
EV_SYN, EV_KEY, SYN_REPORT = 0, 1, 0
UI_SET_EVBIT, UI_SET_KEYBIT = 0x40045564, 0x40045565
UI_DEV_SETUP, UI_DEV_CREATE, UI_DEV_DESTROY = 0x405c5503, 0x5501, 0x5502

args = sys.argv[1:]
hold = 0.15
if "--hold" in args:
    i = args.index("--hold"); hold = float(args[i + 1]); del args[i:i + 2]
keys = [CODES[a] for a in args]
fd = os.open("/dev/uinput", os.O_WRONLY | os.O_NONBLOCK)
fcntl.ioctl(fd, UI_SET_EVBIT, EV_KEY)
for code in CODES.values():
    fcntl.ioctl(fd, UI_SET_KEYBIT, code)
# struct uinput_setup { struct input_id { u16 bustype, vendor, product, version }; char name[80]; u32 ff_effects_max; }
setup = struct.pack("HHHH80sI", 0x03, 0x1234, 0x5678, 1, b"probe-keyboard", 0)
fcntl.ioctl(fd, UI_DEV_SETUP, setup)
fcntl.ioctl(fd, UI_DEV_CREATE)
time.sleep(1.0)  # let the compositor pick the device up

def emit(type_, code, value):
    os.write(fd, struct.pack("llHHi", 0, 0, type_, code, value))

for k in keys:
    emit(EV_KEY, k, 1); emit(EV_SYN, SYN_REPORT, 0); time.sleep(0.03)
time.sleep(hold)
for k in reversed(keys):
    emit(EV_KEY, k, 0); emit(EV_SYN, SYN_REPORT, 0); time.sleep(0.03)
time.sleep(0.3)
fcntl.ioctl(fd, UI_DEV_DESTROY)
os.close(fd)
