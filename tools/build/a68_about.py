#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-Fan-Module-1.0
"""2.0.0a68: the standard About window (Mark, 2026-12-13; vassal-base v0.15.0 vbase.about). Run from the repository
root:  python3 tools/build/a68_about.py
Adds the module's code hook <cov.CongressOfVienna/> (src/cov) to buildFile.xml and sets the version.
Idempotent: a change already present is skipped."""
import re

VERSION = '2.0.0a68'
HOOK = '<cov.CongressOfVienna/>'

bf = open('dist/buildFile.xml', encoding='utf-8').read()
bf = re.sub(r'(<VASSAL\.build\.GameModule [^>]*?\bversion=")[^"]*"', r'\g<1>%s"' % VERSION, bf, count=1)
if HOOK not in bf:
    m = re.search(r'<VASSAL\.build\.GameModule [^>]*>\n', bf)
    bf = bf[:m.end()] + '    ' + HOOK + '\n' + bf[m.end():]
open('dist/buildFile.xml', 'w', encoding='utf-8').write(bf)

md = open('dist/moduledata', encoding='utf-8').read()
md = re.sub(r'<version>[^<]*</version>', '<version>%s</version>' % VERSION, md, count=1)
open('dist/moduledata', 'w', encoding='utf-8').write(md)

pom = open('pom.xml', encoding='utf-8').read()
pom = re.sub(r'(<artifactId>CongressOfVienna</artifactId>\s*<version>)[^<]*', r'\g<1>' + VERSION, pom, count=1)
open('pom.xml', 'w', encoding='utf-8').write(pom)
print('a68 About hook applied')
