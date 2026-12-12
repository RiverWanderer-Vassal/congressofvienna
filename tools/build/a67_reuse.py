#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-Fan-Module-1.0 (see LICENSE): Congress of Vienna build and triage scripts.
"""2.0.0a67: "Reusing this module" (Mark, 2026-12-12): anyone reusing material from the module is pointed to GMT
Games' Fan Creation Policy. Run from the repository root after a66:
    python3 tools/build/a67_reuse.py
Sets the version (buildFile, moduledata, pom) and adds the statement to dist/LICENSE.txt. Idempotent."""
import re

VERSION = '2.0.0a67'
REUSE = """
Reusing this module
Thinking of reusing material from this module? GMT Games' content in it (the art, map, counters and cards, the
game's names, and any card or rules text) is copyright and TM GMT Games, LLC. You may reuse it only under GMT Games'
Fan Creation Policy, https://www.gmtgames.com/t-licensing.aspx; for anything that policy does not allow, ask GMT
Games (licensing@gmtgames.com). The module's code is under the licences set out in LICENSE in the source,
https://github.com/RiverWanderer-Vassal/congressofvienna (the module: LGPL 2.1; Mark Benson's tools/ scripts: Fan
Module Source Licence 1.0).
"""

bf = open('dist/buildFile.xml', encoding='utf-8').read()
bf = re.sub(r'(<VASSAL\.build\.GameModule [^>]*?\bversion=")[^"]*"', r'\g<1>%s"' % VERSION, bf, count=1)
open('dist/buildFile.xml', 'w', encoding='utf-8').write(bf)
md = open('dist/moduledata', encoding='utf-8').read()
md = re.sub(r'<version>[^<]*</version>', '<version>%s</version>' % VERSION, md, count=1)
open('dist/moduledata', 'w', encoding='utf-8').write(md)
pom = open('pom.xml', encoding='utf-8').read()
pom = re.sub(r'(<artifactId>CongressOfVienna</artifactId>\s*<version>)[^<]*', r'\g<1>' + VERSION, pom, count=1)
open('pom.xml', 'w', encoding='utf-8').write(pom)
lic = open('dist/LICENSE.txt', encoding='utf-8').read()
if 'Reusing this module' not in lic:
    open('dist/LICENSE.txt', 'w', encoding='utf-8').write(lic.rstrip('\n') + '\n' + REUSE)
print('a67 applied')
