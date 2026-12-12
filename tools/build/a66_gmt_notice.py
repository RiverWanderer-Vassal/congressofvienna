#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-Fan-Module-1.0 (see LICENSE): Congress of Vienna build script.
"""2.0.0a66: GMT notice in three lines (Mark, 2026-12-12, GMT Fan Creation Policy gmtgames.com/t-licensing.aspx).
Run from the repository root after a65:
    python3 tools/build/a66_gmt_notice.py
- The About box (ModuleOther1 / moduledata extra1) and dist/LICENSE.txt carry the three lines.
- dist/LICENSE.txt also says which licence covers what (see LICENSE).
Idempotent."""
import re

VERSION = '2.0.0a66'
NOTICE = ["Vassal module produced under GMT Games' Fan Creation Policy (gmtgames.com/t-licensing.aspx).",
          'All original game content for Congress of Vienna is copyright and TM GMT Games, LLC, and may be used only under that policy.',
          'An unofficial community project; not an official GMT Games release.']
LICENCE = """
Module: by Fredrik Lindner & Mark Benson, under the GNU Lesser General Public License 2.1. Mark Benson's build and
triage scripts in the source (tools/) are under the Fan Module Source Licence 1.0: use only for Congress of Vienna in
Vassal or CyberBoard, within GMT Games' Fan Creation Policy, free of charge; no ports, no commercial use. Source and
full licence texts: https://github.com/RiverWanderer-Vassal/congressofvienna (LICENSE says which files each covers).
"""
about = ''.join('&lt;br&gt;' + n.replace("'", '&apos;') for n in NOTICE)

bf = open('dist/buildFile.xml', encoding='utf-8').read()
bf = re.sub(r'ModuleOther1="[^"]*"', lambda m: 'ModuleOther1="%s"' % about, bf, count=1)
bf = re.sub(r'(<VASSAL\.build\.GameModule [^>]*?\bversion=")[^"]*"', r'\g<1>%s"' % VERSION, bf, count=1)
open('dist/buildFile.xml', 'w', encoding='utf-8').write(bf)

md = open('dist/moduledata', encoding='utf-8').read()
md = re.sub(r'<version>[^<]*</version>', '<version>%s</version>' % VERSION, md, count=1)
md = re.sub(r'<extra1/>|<extra1>[^<]*</extra1>', lambda m: '<extra1>%s</extra1>' % about, md, count=1)
open('dist/moduledata', 'w', encoding='utf-8').write(md)

pom = open('pom.xml', encoding='utf-8').read()
pom = re.sub(r'(<artifactId>CongressOfVienna</artifactId>\s*<version>)[^<]*', r'\g<1>' + VERSION, pom, count=1)
open('pom.xml', 'w', encoding='utf-8').write(pom)

open('dist/LICENSE.txt', 'w', encoding='utf-8').write('\n'.join(NOTICE) + '\n' + LICENCE)
print('a66 GMT notice applied')
