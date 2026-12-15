"""Write a Claude Code session that holds hand-written Hive replies, so that
rendering can be checked with `claude --resume <id>` and no model request.

usage: make_replay.py <template.jsonl> <cwd> <config-dir>
The template is a real session of the same Claude Code build (user and
assistant records); only ids, cwd and texts are replaced.
"""
import json, os, re, sys, uuid

TURNS = [
    ("Owners should be able to remove a member.",
     """The request is to let owners remove a member. Underneath it is a rule we never decided: does a removed member keep anything, or is it as if they had never joined? The rule also touches what Tilda (Tester) found about archived clubs last week, which still holds.

Cora (Customer): The people this happens to are rarely troublemakers. They are members who moved away and never left. A cold "you have been removed" reads as a punishment, and some of them write to the owner or to support to ask what they did wrong. Owners tidy their lists once or twice a year, so a club of forty removes five or six members at once. She would send no message at all, or one that says plainly that the owner tidied the list.

**Tilda (Tester):** A member removed while one of their join requests is pending is left with a request nobody can answer.

I recommend Cora's version without a message, and withdrawing pending requests together with the membership. It gives up telling the member why, which we can add later. Should a removed member be told, or not?"""),
    ("Not told. What about running the deletion of a whole club?",
     """Two ways of running the deletion remain, and Diego and I judge them differently.

- **Anders (Architect):** Delete in the request. Members see the club vanish at once, and there is never a half-deleted club for support to explain.
- **Diego (Developer):** Queue it. Clubs with ten thousand messages already time out in the request today, and a job can be retried without the owner doing anything.

The difference is what a member sees during the minutes a large deletion takes. I would take Diego's queue and hide the club while the job runs: a half-visible club is worse than a short delay. Which way should it run?"""),
    ("Queue it.",
     """The product definition of `remove-member` is complete, and `validate remove-member` reports no problem.

Decided with you:
- A removed member is not told.
- Their pending join requests are withdrawn with the membership.
- Only an owner removes a member, and never the last owner.

Decided under your delegation:
- The removal shows in the club's activity list as "removed by an owner".

Nothing is open. Next, if you want: `design`, led by Anders (Architect)."""),
    ("Why not a message?",
     """Cora (Customer): Because the message is the part members remember. In the interviews from the spring, the members who had been removed from a club did not mind losing access; most of them had not opened the club in months. What they minded was being told, in a sentence that sounded like a verdict, by a club they had once liked. Two of them asked support whether their account had been reported. A message that says nothing about why is read as the worst reason.

She also thinks owners will not want to write a reason each time: the tidying happens in a batch, and a field nobody fills in becomes a field that says "no reason given", which is worse than silence.

That is why I recommended no message. If you want one later, it would be a separate decision about wording, not about the rule."""),
    ("Show me how the two ways compare.",
     """## Comparison

The measurements are in [the guide](https://example.com/guide):

| Way | Longest wait | Retry |
| --- | --- | --- |
| In the request | 40 s | by the owner |
| Queued | none | automatic |

Diego (Developer): The queue needs one new table and this call:

```js
queue.add({ job: 'delete-club', clubId })
```

What has to hold, in this order:

1. The club is hidden at once.
2. **Tilda (Tester):** A job that fails twice must be visible to someone. Today it would end silently.
3. The data is removed within a day.

> **Cora (Customer):** Tell the owner when it is done.

That is all. `design` can start."""),
]


def main(template, cwd, config):
    recs = [json.loads(l) for l in open(template) if l.strip()]
    user_t = next(r for r in recs if r['type'] == 'user')
    asst_t = next(r for r in recs if r['type'] == 'assistant')
    sid = str(uuid.uuid4())
    out, parent = [], None
    for prompt, reply in TURNS:
        u = json.loads(json.dumps(user_t))
        a = json.loads(json.dumps(asst_t))
        u.update(uuid=str(uuid.uuid4()), parentUuid=parent, sessionId=sid, cwd=cwd, promptId=str(uuid.uuid4()))
        u['message'] = {'role': 'user', 'content': prompt}
        a.update(uuid=str(uuid.uuid4()), parentUuid=u['uuid'], sessionId=sid, cwd=cwd)
        a['message']['id'] = 'msg_replay_' + uuid.uuid4().hex[:16]
        a['message']['content'] = [{'type': 'text', 'text': reply}]
        a.pop('requestId', None)
        out += [u, a]
        parent = a['uuid']
    slug = re.sub(r'[^A-Za-z0-9]', '-', cwd)
    d = os.path.join(config, 'projects', slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, sid + '.jsonl'), 'w') as f:
        f.write('\n'.join(json.dumps(r, ensure_ascii=False) for r in out) + '\n')
    print(sid)


if __name__ == '__main__':
    main(*sys.argv[1:4])
