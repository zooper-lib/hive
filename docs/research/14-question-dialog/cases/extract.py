"""Print, for each session of the throwaway folder, the question tool's result
as the model received it and everything the model wrote afterwards.
usage: extract.py <projects-dir-of-folder> [session ids...]"""
import json, glob, os, sys
d = sys.argv[1]; want = sys.argv[2:]
for f in sorted(glob.glob(os.path.join(d, '*.jsonl')), key=os.path.getmtime):
    sid = os.path.basename(f)[:-6]
    if want and sid not in want: continue
    recs = [json.loads(l) for l in open(f) if l.strip()]
    print('=== session', sid, '| version', next((r.get('version') for r in recs if r.get('version')), '?'))
    seen = False
    for r in recs:
        c = r.get('message', {}).get('content')
        if not isinstance(c, list): continue
        for it in c:
            if it.get('type') == 'tool_use' and it.get('name') == 'AskUserQuestion':
                print('ASKED:', json.dumps(it['input'], ensure_ascii=False)); seen = True
            elif it.get('type') == 'tool_result' and seen:
                t = it.get('content'); t = t if isinstance(t, str) else ' '.join(x.get('text', '') for x in t if isinstance(x, dict))
                print('RESULT (is_error=%s):' % it.get('is_error', False), repr(t))
                tur = r.get('toolUseResult')
                if tur is not None: print('toolUseResult:', json.dumps(tur, ensure_ascii=False)[:600])
            elif it.get('type') == 'text' and seen and r.get('type') == 'assistant':
                print('MODEL AFTER:', repr(it['text']))
