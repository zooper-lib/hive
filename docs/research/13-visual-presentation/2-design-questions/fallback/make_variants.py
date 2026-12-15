"""Copy hive-look once per failure mode, with the fault injected into the
AssistantMessage hook. usage: make_variants.py <hive-look> <out-dir>"""
import os, shutil, sys
SRC, OUT = sys.argv[1], sys.argv[2]
ANCHOR_HEAD = """    const head = first?.type === 'text'
      ? await next({ ...e, props: { ...e.props, text: first.text } })
      : null"""
ANCHOR_RET = """    return (
      <Box flexDirection="column">
        {bullet ? null : head}"""
V = {
  # 1 an exception thrown by the module, before any call into the engine
  'f1-throw-before-next': [(ANCHOR_HEAD, "    if (parts.length > 0) throw new Error('injected f1')\n" + ANCHOR_HEAD)],
  # 2 an exception thrown after the engine was handed the shortened text
  'f2-throw-after-short-next': [(ANCHOR_HEAD, ANCHOR_HEAD + "\n    if (head) throw new Error('injected f2')")],
  # 3 a tree refused after the hook returns, engine handed the shortened text (the observed case)
  'f3-refused-tree-short-next': [(ANCHOR_RET, ANCHOR_RET.replace("{bullet ? null : head}", "<Box width={2}>{head}</Box>"))],
  # 4 a tree refused after the hook returns, engine handed the original props
  'f4-refused-tree-full-next': [(ANCHOR_HEAD, ANCHOR_HEAD.replace("{ ...e, props: { ...e.props, text: first.text } }", "e")),
                                (ANCHOR_RET, ANCHOR_RET.replace("{bullet ? null : head}", "<Box width={2}>{head}</Box>"))],
  # 5 a call into the engine with props it must refuse (text not a string)
  'f5-invalid-props-to-engine': [(ANCHOR_HEAD, ANCHOR_HEAD.replace("text: first.text", "text: 42 as unknown as string"))],
  # 6 original props handed down first, then the shortened text, then a refused tree
  'f6-full-then-short-refused': [(ANCHOR_HEAD, "    await next(e)\n" + ANCHOR_HEAD),
                                 (ANCHOR_RET, ANCHOR_RET.replace("{bullet ? null : head}", "<Box width={2}>{head}</Box>"))],
}
for name, edits in V.items():
    d = os.path.join(OUT, name); shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns('types'))  # .claude-plugin/types is regenerated
    shutil.copytree(os.path.join(SRC, 'types'), os.path.join(d, 'types'))
    p = os.path.join(d, 'hooks', 'register.tsx'); s = open(p).read()
    for a, b in edits:
        assert s.count(a) == 1, (name, a[:40]); s = s.replace(a, b)
    open(p, 'w').write(s); print(name)

# Alternative design: a reply the module takes over is drawn wholly by the
# module, with no shortened hand-over to the engine; the same faults on it.
NOHAND = (ANCHOR_HEAD, """    const head = first?.type === 'text' ? <Markdown text={first.text} /> : null""")
V2 = {
  'm0-no-handover': [NOHAND],
  'm1-no-handover-throw-late': [NOHAND, (ANCHOR_RET, "    if (head || rest.length) throw new Error('injected m1')\n" + ANCHOR_RET)],
  'm2-no-handover-refused-tree': [NOHAND, (ANCHOR_RET, ANCHOR_RET.replace("{bullet ? null : head}", "<Box width={2}><Text>{head}</Text></Box>"))],
}
for name, edits in V2.items():
    d = os.path.join(OUT, name); shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(SRC, d)
    p = os.path.join(d, 'hooks', 'register.tsx'); s = open(p).read()
    for a, b in edits:
        assert s.count(a) == 1, (name, a[:40]); s = s.replace(a, b)
    open(p, 'w').write(s); print(name)
