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
 ('r5 heading', 'Comparison'), ('r5 link', 'the guide'), ('r5 table head', 'Longest wait'), ('r5 table cell', 'by the owner'),
 ('r5 Diego aside', 'one new table and this call'), ('r5 code', "queue.add({ job: 'delete-club', clubId })"),
 ('r5 item 1', '1. The club is hidden at once'), ('r5 Tilda item', 'fails twice must be visible'), ('r5 item 3', '3. The data is removed within a day'),
 ('r5 Cora quote', 'Tell the owner when it is done'), ('r5 closing', 'design can start'),
]
t = re.sub(r'\s+', ' ', open(sys.argv[1]).read())
missing = [n for n, p in PHRASES if p not in t]
notices = sorted(set(re.findall(r'hive: ui[^.]{0,160}', t)))
twice = [n for n, p in PHRASES if t.count(p) > 1]
print('repeated:', twice or 'none')
print('missing:', missing or 'none'); [print('notice:', n) for n in notices]
