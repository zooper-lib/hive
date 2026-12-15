"""Which passages of the replayed replies are on screen. usage: check.py <view.txt>"""
import re, sys
PHRASES = [
 ('r1 lead opening', 'Underneath it is a rule we never decided'),
 ('r1 Cora aside', 'rarely troublemakers'),
 ('r1 Tilda aside', 'request nobody can answer'),
 ('r1 lead closing', "I recommend Cora's version"),
 ('r2 lead opening', 'Diego and I judge them differently'),
 ('r2 Anders item', 'Members see the club vanish at once'),
 ('r2 Diego item', 'ten thousand messages'),
 ('r2 lead closing', 'a half-visible club is worse'),
 ('r3 summary (no asides)', 'Decided under your delegation'),
 ('r4 Cora aside', 'the part members remember'),
 ('r4 lead closing', 'separate decision about wording'),
]
t = re.sub(r'\s+', ' ', open(sys.argv[1]).read())
missing = [n for n, p in PHRASES if p not in t]
notices = sorted(set(re.findall(r'hive-look: [^.]{0,160}', t)))
print('missing:', missing or 'none'); [print('notice:', n) for n in notices]
