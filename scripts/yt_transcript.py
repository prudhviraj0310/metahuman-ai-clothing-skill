"""Paste YouTube links, get transcripts. Usage: python3 -I yt_transcript.py <link or id> [more...]
Needs yt-dlp. Saves to ~/GameClothing/research/metahuman-clothing/transcripts and prints the path.
Videos without captions are reported, not guessed."""
import json, os, re, subprocess, sys, urllib.request
OUT = os.path.expanduser(os.environ.get('YT_TRANSCRIPT_DIR', '~/GameClothing/research/metahuman-clothing/transcripts'))

def vid(s):
    m = re.search(r'(?:v=|youtu\.be/|shorts/|live/|embed/)([\w-]{11})', s)
    return m[1] if m else (s if re.fullmatch(r'[\w-]{11}', s) else None)

def pick(i):
    s, a = i.get('subtitles') or {}, i.get('automatic_captions') or {}
    lang = (i.get('language') or 'en').split('-')[0]
    for pool, keys in ((s, ['en', 'en-US', 'en-GB']), (a, ['en-orig']), (s, [lang]), (a, [lang + '-orig', lang]), (a, ['en'])):
        for k in keys:
            for f in pool.get(k, []):
                if f.get('ext') == 'json3': return k, f['url']
    return None, None

def one(v):
    r = subprocess.run(['yt-dlp', '--no-warnings', '-q', '-J', '--skip-download', '--ignore-no-formats-error',
                        '--', 'https://www.youtube.com/watch?v=' + v], capture_output=True, text=True, timeout=180)
    if not r.stdout: return print(v, 'could not be read:', r.stderr[-150:].strip())
    i = json.loads(r.stdout); lang, url = pick(i)
    if not url: return print(v, 'has no captions:', i.get('title'))
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    d = json.loads(urllib.request.urlopen(req, timeout=60).read())
    out, last = [], -99
    for e in d.get('events', []):
        t = ''.join(x.get('utf8', '') for x in e.get('segs') or []).replace('\n', ' ').strip()
        if not t: continue
        s = e.get('tStartMs', 0) // 1000
        if s - last >= 45: out.append(f'\n[{s//60}:{s%60:02d}]'); last = s
        out.append(t)
    os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, v + '.txt')
    ch = ' | '.join(f"{int(c['start_time'])//60}:{int(c['start_time'])%60:02d} {c['title']}" for c in i.get('chapters') or [])
    with open(p, 'w') as f:
        f.write(f"# {i.get('title')}\nchannel: {i.get('channel')} | date {i.get('upload_date')} | views {i.get('view_count')} | {i.get('duration')}s | lang {lang}\n"
                f"chapters: {ch}\n--desc--\n{(i.get('description') or '')[:1500]}\n--transcript--\n{' '.join(out)}\n")
    print(f"{i.get('title')}\n  {len(' '.join(out).split())} words -> {p}")

for a in sys.argv[1:]:
    v = vid(a)
    try: one(v) if v else print('not a YouTube link:', a)
    except Exception as e: print(a, 'failed:', str(e)[:120])
