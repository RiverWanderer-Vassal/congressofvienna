#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-Fan-Module-1.0 (see LICENSE): Congress of Vienna build and triage scripts.
"""2.0.0a65: GMT Fan Creation Policy (gmtgames.com/t-licensing.aspx; Mark, 2026-12-12). Run from the repository root:
    python3 tools/build/a65_gmt_notice.py
- The policy's notice, word for word, in the About box (ModuleOther1 / moduledata extra1) and dist/LICENSE.txt.
- Help links to GMT's own published rules (no rule book bundled in the module).
Idempotent: a change already present is skipped."""
import re

VERSION = '2.0.0a65'
NOTICE = ['Unofficial, fan-made Vassal module; not an official GMT Games release.',
          'All original game content for Congress of Vienna is copyright and TM GMT Games, LLC.']
BASE = 'https://gmtwebsiteassets.s3.us-west-2.amazonaws.com/CongressOfVienna/'
RULES = [('Oct_2025_CoV_Living_Rulebook_.pdf', '- Rules: Living Rulebook (GMT)'),
         ('CoV_Playbook_1E_edited_Oct_25).pdf', '- Playbook: Living Playbook (GMT)'),
         ('4.9.25_CoV_MilitaryEvent_Initial%2BSituation_Handicap_Cards_Clarifications_and_Errata.pdf',
          '- Card Clarifications &amp; Errata (GMT)'),
         ('CoV_Quick_Start_Booklet_1M.pdf', '- Quick Start Rules Summary (GMT)')]
about = ''.join('&lt;br&gt;' + n for n in NOTICE)

bf = open('dist/buildFile.xml', encoding='utf-8').read()
bf = re.sub(r'ModuleOther1="[^"]*"', 'ModuleOther1="%s"' % about, bf, count=1)
bf = re.sub(r'(<VASSAL\.build\.GameModule [^>]*?\bversion=")[^"]*"', r'\g<1>%s"' % VERSION, bf, count=1)
anchor = 'title="GMT Game Page"/>\n'
assert bf.count(anchor) == 1
if 'Living Rulebook (GMT)' not in bf:
    ins = ''.join('        <VASSAL.build.module.documentation.BrowserHelpFile startingPage="%s%s" title="%s"/>\n'
                  % (BASE, f, t) for f, t in RULES)
    bf = bf.replace(anchor, anchor + ins)
open('dist/buildFile.xml', 'w', encoding='utf-8').write(bf)

md = open('dist/moduledata', encoding='utf-8').read()
md = re.sub(r'<version>[^<]*</version>', '<version>%s</version>' % VERSION, md, count=1)
md = re.sub(r'<extra1/>|<extra1>[^<]*</extra1>', '<extra1>%s</extra1>' % about, md, count=1)
open('dist/moduledata', 'w', encoding='utf-8').write(md)

pom = open('pom.xml', encoding='utf-8').read()
pom = re.sub(r'(<artifactId>CongressOfVienna</artifactId>\s*<version>)[^<]*', r'\g<1>' + VERSION, pom, count=1)
open('pom.xml', 'w', encoding='utf-8').write(pom)

open('dist/LICENSE.txt', 'w', encoding='utf-8').write('\n'.join(NOTICE) + '\n')
print('a65 GMT notice applied')
