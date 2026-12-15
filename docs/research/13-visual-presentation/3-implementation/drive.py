"""Drive an interactive TUI in a pseudo-terminal and snapshot its screen.

usage: drive.py <name> <cols> <rows> <script.json> -- <command...>
script.json: list of steps: {"wait": regex, "timeout": s} | {"sleep": s}
             | {"send": text} | {"paste": text} | {"snap": label}
Writes <name>-<label>.txt and <name>-<label>.html (colors kept).
"""
import html, json, os, pty, re, select, sys, time

import pyte

name, cols, rows, script_path = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cmd = sys.argv[sys.argv.index('--') + 1:]
steps = json.load(open(script_path))
out_dir = os.path.dirname(os.path.abspath(script_path))

screen = pyte.HistoryScreen(cols, rows, history=2000)
stream = pyte.ByteStream(screen)
raw = bytearray()

pid, fd = pty.fork()
if pid == 0:
    os.environ['TERM'] = 'xterm-256color'
    os.environ['COLORTERM'] = 'truecolor'
    os.environ['COLUMNS'] = str(cols)
    os.environ['LINES'] = str(rows)
    os.execvp(cmd[0], cmd)

import fcntl, struct, termios
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack('HHHH', rows, cols, 0, 0))


def pump(seconds):
    end = time.time() + seconds
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], 0.05)
        if r:
            try:
                data = os.read(fd, 65536)
            except OSError:
                return False
            if not data:
                return False
            raw.extend(data)
            stream.feed(data)
            # answer cursor-position and device-attribute queries
            if b'\x1b[6n' in data:
                y, x = screen.cursor.y + 1, screen.cursor.x + 1
                os.write(fd, f'\x1b[{y};{x}R'.encode())
            if b'\x1b]10;?' in data:
                os.write(fd, b'\x1b]10;rgb:dddd/dddd/dddd\x1b\\')
            if b'\x1b]11;?' in data:
                os.write(fd, b'\x1b]11;rgb:1e1e/1e1e/1e1e\x1b\\')
            if b'\x1b[c' in data or b'\x1b[0c' in data:
                os.write(fd, b'\x1b[?62;22c')
    return True


def text():
    return '\n'.join(screen.display)


COLORS = {'black': '#000', 'red': '#c33', 'green': '#3a3', 'brown': '#b80', 'blue': '#36c',
          'magenta': '#a3a', 'cyan': '#3aa', 'white': '#ccc', 'default': None}


def color(c):
    if c in COLORS:
        return COLORS[c]
    if re.fullmatch(r'[0-9a-fA-F]{6}', c):
        return '#' + c
    return None


def snap(label):
    base = os.path.join(out_dir, f'{name}-{label}')
    open(base + '.txt', 'w').write(text())
    lines = []
    for y in range(rows):
        row = screen.buffer[y]
        parts = []
        for x in range(cols):
            ch = row[x]
            LIGHT = os.environ.get('LIGHT') == '1'
            fg = color(ch.fg) if not ch.reverse else ('#fff' if LIGHT else '#1e1e1e')
            bg = color(ch.bg) if not ch.reverse else (color(ch.fg) or '#ddd')
            style = []
            if fg: style.append(f'color:{fg}')
            if bg: style.append(f'background:{bg}')
            if ch.bold: style.append('font-weight:bold')
            if ch.italics: style.append('font-style:italic')
            data = html.escape(ch.data or ' ')
            parts.append(f'<span style="{";".join(style)}">{data}</span>' if style else data)
        lines.append(''.join(parts))
    open(base + '.html', 'w').write(
        ('<pre style="background:#fff;color:#222;' if os.environ.get('LIGHT') == '1' else '<pre style="background:#1e1e1e;color:#ddd;')
        + 'font:13px/1.25 Menlo,monospace;padding:12px">'
        + '\n'.join(lines) + '</pre>')
    open(base + '.raw', 'wb').write(bytes(raw))
    print(f'snap {label}: {base}.txt')


for step in steps:
    if 'wait' in step:
        deadline = time.time() + step.get('timeout', 60)
        while time.time() < deadline:
            if not pump(0.3):
                break
            if re.search(step['wait'], text()):
                break
        else:
            print('timeout waiting for', step['wait'])
    elif 'idle' in step:
        # the turn ended: no 'esc to interrupt' for a few seconds
        deadline, quiet = time.time() + step['idle'], None
        while time.time() < deadline:
            pump(0.3)
            if re.search(r'esc to interrupt', text()): quiet = None
            elif quiet is None: quiet = time.time()
            elif time.time() - quiet > 5: break
        else: print('timeout waiting for idle')
    elif 'if' in step:
        if re.search(step['if'], text()):
            os.write(fd, step['then'].encode()); pump(1.0)
    elif 'sleep' in step:
        pump(step['sleep'])
    elif 'send' in step:
        os.write(fd, step['send'].encode())
        pump(0.3)
    elif 'paste' in step:
        os.write(fd, b'\x1b[200~' + step['paste'].encode() + b'\x1b[201~')
        pump(0.5)
    elif 'snap' in step:
        snap(step['snap'])

try:
    os.kill(pid, 9)
except Exception:
    pass
