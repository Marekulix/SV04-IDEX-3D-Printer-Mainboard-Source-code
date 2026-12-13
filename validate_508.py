#!/usr/bin/env python3
import pathlib,sys,hashlib,json
root=pathlib.Path(sys.argv[1]); manifest=json.loads(pathlib.Path(sys.argv[2]).read_text())
for rel,expected in manifest["critical_sha256"].items():
 p=root/rel
 assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==expected, 'source hash mismatch: '+rel
s=(root/'Marlin/src/lcd/e3v2/creality/LCD_RTS.cpp').read_text()
assert 'leveling_is_valid()' in s and 'sv04_mesh_hmi::ValidityVp' in s
assert s.count('SV04Claude_C3_PostSaveVerify(')==2
assert 'SV04Claude_C3_EepromReadback()' in s
assert 'SV04_504_MESH_PUBLISH_BEGIN' not in s
assert '#define SHORT_BUILD_VERSION "SV04-NEXT-508"' in (root/'Marlin/src/inc/Version.h').read_text()
assert 'SV04-NEXT-508 G28_GUARDED DWIN_VERSION=480 M119_DIAG=ON' in (root/'Marlin/src/gcode/host/M115.cpp').read_text()
assert (root/'platformio.ini').is_file()
print('PASS: C3 + bestehender 480-Meshpfad, Version 508, G28/Motion/Displayheader Hashes')
