#!/usr/bin/env python3
"""Validate the generated QuestPatcher QMOD before publishing it."""
import json
import struct
import sys
import zipfile

path = sys.argv[1] if len(sys.argv) > 1 else "MONKE-MENU.qmod"
with zipfile.ZipFile(path) as archive:
    names = archive.namelist()
    if names.count("mod.json") != 1:
        raise SystemExit("ERROR: QMOD must contain exactly one root mod.json")
    manifest = json.loads(archive.read("mod.json"))
    if not isinstance(manifest, dict):
        raise SystemExit("ERROR: mod.json must contain a JSON object")
    required = ("name", "id", "version", "packageId", "modFiles")
    missing = [key for key in required if key not in manifest]
    if missing:
        raise SystemExit("ERROR: missing manifest fields: " + ", ".join(missing))
    files = set(names)
    for key in ("modFiles", "lateModFiles", "libraryFiles"):
        for item in manifest.get(key, []):
            if item not in files:
                raise SystemExit(f"ERROR: {key} entry is missing from archive: {item}")
    native_files = manifest.get("modFiles", [])
    if not native_files:
        raise SystemExit("ERROR: manifest has no modFiles")
    for item in native_files:
        data = archive.read(item)
        if len(data) < 20 or data[:4] != b"\\x7fELF":
            raise SystemExit(f"ERROR: {item} is not an ELF shared library")
        elf_class = data[4]
        byte_order = data[5]
        if elf_class != 2 or byte_order != 1:
            raise SystemExit(f"ERROR: {item} is not a 64-bit little-endian ELF")
        machine = struct.unpack_from("<H", data, 18)[0]
        if machine != 183:
            raise SystemExit(f"ERROR: {item} is not AArch64 (machine={machine})")
print(f"QMOD validation passed: {path}")
print("Manifest:", manifest["id"], manifest["version"], "->", ", ".join(native_files))
