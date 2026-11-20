#!/usr/bin/env python3
"""Enable Android Developer Options mock-location app eligibility.

ACCESS_MOCK_LOCATION is a manifest candidate marker. The user must still
explicitly select the app in Developer Options, and positions stay flagged mock.
"""
import pathlib
import sys
import xml.etree.ElementTree as ET

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
manifest = root / 'app/src/main/AndroidManifest.xml'
gradle = root / 'app/build.gradle.kts'

src = manifest.read_text(encoding='utf-8')
permission = '<uses-permission android:name="android.permission.ACCESS_MOCK_LOCATION" />'
anchor = '<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />'
if permission not in src:
    if src.count(anchor) != 1:
        raise SystemExit('Could not locate the precise manifest insertion point')
    src = src.replace(anchor, anchor + '\n    ' + permission, 1)
if src.count(permission) != 1:
    raise SystemExit('Unexpected duplicate mock-location permission')
ET.fromstring(src)
manifest.write_text(src, encoding='utf-8')

build = gradle.read_text(encoding='utf-8')
if 'versionCode = 1' in build and 'versionName = "1.0"' in build:
    build = build.replace('versionCode = 1', 'versionCode = 2', 1)
    build = build.replace('versionName = "1.0"', 'versionName = "1.1"', 1)
elif 'versionCode = 2' not in build or 'versionName = "1.1"' not in build:
    raise SystemExit('Unexpected Android app version settings')
gradle.write_text(build, encoding='utf-8')
print('OK: ACCESS_MOCK_LOCATION requested exactly once; versionCode=2; versionName=1.1')
