"""Build the journey map for the Dogument concept.

Run from the dogument-ui folder:  python3 tools/build.py

- Regenerates the journey cards in workflows.html
- Adds "where this screen sits" navigation under every screen on
  mobile.html and web.html (previous / next step in each journey, plus
  a link to the same step in the other version)
- Fails loudly if a journey points at a screen that doesn't exist, or
  if any screen is missing from every journey
"""
import re, sys, html as H
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (journey title, who, [(step label, mobile screen number, desktop W number)])
# None means the step only exists in one version (only the admin dashboard).
JOURNEYS = [
    ("Owner gets started", "Owner", [("Welcome", 1, 54), ("Cookie choices", 65, 58), ("Sign in", 9, 1), ("Create account", 64, 57), ("Add a dog", 12, 50), ("Smart import", 31, 28), ("Home", 2, 2)]),
    ("Returning owner signs in", "Owner", [("Sign in with Face ID", 69, 62), ("Home", 2, 2)]),
    ("Build the Life File", "Owner", [("Life File", 3, 3), ("Fill in by voice", 32, 29), ("Edit a section", 13, 51), ("Story & evidence", 4, 4), ("Upload a document", 14, 4), ("Gap check", 34, 31), ("Annual review", 23, 42)]),
    ("Share with a carer", "Owner → carer → owner", [("Care Circle", 6, 5), ("Share care", 5, 5), ("Carer opens invite", 10, 48), ("Carer signs in", 9, 1), ("Carer accepts terms", 64, 57), ("Carer view", 7, 6), ("Choose language", 37, 34), ("Ask about Freddie", 33, 30), ("Owner sees care log", 22, 32), ("Owner reads summary", 35, 32), ("Revoke", 6, 5), ("Access ended", 11, 49)]),
    ("Be ready for an emergency", "Owner", [("Her people", 16, 53), ("First 24", 15, 52), ("AI draft", 36, 33)]),
    ("Write the personal letter", "Owner", [("Life File", 3, 3), ("Letter questions", 44, 21), ("Letter draft", 45, 21), ("Write by hand", 28, 7), ("Who can read it", 46, 22)]),
    ("Lost dog", "Owner → finder → owner", [("Tag & finder", 17, 8), ("Lost-mode poster", 38, 35), ("Found-dog page", 8, 55), ("Scan alert", 26, 45)]),
    ("Temporary care", "Owner → carer", [("Care Circle", 6, 5), ("Arrange care", 47, 23), ("Plan", 48, 24), ("Vet authorisation", 49, 24), ("Carer accepts", 10, 48), ("Check-ins", 50, 25)]),
    ("Rehoming", "Owner → new owner", [("Care Circle", 6, 5), ("Arrange care", 47, 23), ("Choose route", 51, 26), ("New owner accepts", 53, 27), ("Transfer checklist", 52, 26)]),
    ("Breeder handover", "Breeder → new owner", [("Breeder portal", 60, 17), ("Verify the puppy", 42, 39), ("New owner accepts", 40, 56)]),
    ("Nose-print identity", "Owner → police / insurer", [("Capture", 30, 38), ("Nose print profile", 41, 37), ("Evidence pack", 43, 40), ("Verify a record", 63, 20)]),
    ("Account & trust", "Owner · all open from Settings", [("Settings", 18, 9), ("Membership", 20, 9), ("AI & your data", 39, 36), ("Export & delete", 19, 9), ("Privacy policy", 66, 59), ("Terms & refunds", 67, 60), ("Trust centre", 58, 15)], "set"),
    ("Everyday extras", "Owner", [("Dogs & household", 21, 41), ("Health & weight", 27, 46), ("ID card & Wallet", 25, 44), ("Handover sheet", 29, 47), ("Life Book", 24, 43)], "set"),
    ("Founders, investors & partners", "Founders · investors · partners", [("Pilot metrics", 54, 11), ("Growth loop", 55, 12), ("Research", 56, 13), ("Unit economics", 57, 14), ("Data room", 59, 16), ("For Business", 61, 18), ("Partner insights", 62, 19)], "set"),
    ("When something goes wrong", "Everyone", [("Page not found", 68, 61), ("Access ended", 11, 49), ("Home", 2, 2)], "set"),
    ("Internal admin", "Dogument team · desktop only", [("Admin dashboard", None, 10)], "set"),
]

e = H.escape

def mobile_ids(src):
    out = {}
    for m in re.finditer(r'<div class="phone[^"]*" id="(s\d+)">', src):
        end = src.index('</section>', m.end())
        n = re.search(r'<div class="n">(\d+)</div>', src[m.end():end])
        out[int(n.group(1))] = m.group(1)
    return out

def web_ids(src):
    return {int(x) for x in re.findall(r'class="browser" id="w(\d+)"', src)}

def check(mob, web):
    errors, usedM, usedW = [], set(), set()
    for title, _, steps, *_k in JOURNEYS:
        for label, mn, wn in steps:
            if mn is not None:
                usedM.add(mn)
                if mn not in mob: errors.append(f"{title}: mobile {mn} does not exist")
            if wn is not None:
                usedW.add(wn)
                if wn not in web: errors.append(f"{title}: web W{wn} does not exist")
            if mn is None and wn != 10: errors.append(f"{title}: '{label}' has no mobile version")
            if wn is None: errors.append(f"{title}: '{label}' has no desktop version")
    for n in sorted(set(mob) - usedM): errors.append(f"mobile {n} is not in any journey")
    for n in sorted(web - usedW): errors.append(f"web W{n} is not in any journey")
    return errors

def link(version, num, mob):
    if num is None: return None
    return f'mobile.html#{mob[num]}' if version == 'm' else f'web.html#w{num}'

def jnav_for(version, num, mob):
    """Navigation block for one screen: journeys it belongs to, prev/next in the same version."""
    rows, other = [], set()
    for title, _, steps, *_k in JOURNEYS:
        idx = [i for i, s in enumerate(steps) if (s[1] if version == 'm' else s[2]) == num]
        for i in idx:
            cur = steps[i][1] if version == 'm' else steps[i][2]
            def neighbour(rng):
                for j in rng:
                    t = steps[j][1] if version == 'm' else steps[j][2]
                    if t is not None and t != cur: return steps[j][0], t
                return None
            prev, nxt = neighbour(range(i - 1, -1, -1)), neighbour(range(i + 1, len(steps)))
            p = f'<a href="{link(version, prev[1], mob)}">← {e(prev[0])}</a>' if prev else '<span class="end">Start</span>'
            n = f'<a href="{link(version, nxt[1], mob)}">{e(nxt[0])} →</a>' if nxt else '<span class="end">End</span>'
            label = title + (' · any order' if _k else '')
            rows.append(f'<div class="jrow"><b>{e(label)}</b>{p}{n}</div>')
            o = steps[i][2] if version == 'm' else steps[i][1]
            if o is not None: other.add(o)
    if not rows: return ''
    if version == 'm':
        ol = ' '.join(f'<a class="ov" href="web.html#w{o}">Desktop W{o}</a>' for o in sorted(other))
    else:
        ol = ' '.join(f'<a class="ov" href="mobile.html#{mob[o]}">Mobile {o:02d}</a>' for o in sorted(other)) or '<span class="end">Desktop only</span>'
    return f'<!--jnav--><div class="jnav">{"".join(rows)}<div class="jrow other"><b>Other version</b>{ol}</div></div><!--/jnav-->'

JNAV_CSS = """/*jnav*/.jnav{margin-top:10px;border:1px solid var(--border);border-radius:14px;background:rgba(255,255,255,.7);padding:6px 10px;font-size:12px}
.jrow{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;padding:5px 0}
.jrow+.jrow{border-top:1px solid var(--muted)}
.jrow b{flex-basis:100%;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--accent)}
.jrow a{color:var(--fg);font-weight:600;text-decoration:none;padding:3px 8px;border-radius:99px;background:var(--paper);border:1px solid var(--border)}
.jrow a:hover{border-color:var(--accent)} .jrow a:focus-visible{outline:2px solid var(--primary);outline-offset:2px}
.jrow a.ov{background:var(--accent-soft);color:#6b4307;border-color:#ecd9b2}
.jrow .end{color:#a8a29e;font-weight:600;padding:3px 0}/*/jnav*/
"""

def add_css(src):
    src = re.sub(r'/\*jnav\*/.*?/\*/jnav\*/\n?', '', src, flags=re.S)
    return src.replace('@media (prefers-reduced-motion:reduce)', JNAV_CSS + '@media (prefers-reduced-motion:reduce)', 1)

def inject_mobile(src, mob):
    src = re.sub(r'<!--jnav-->.*?<!--/jnav-->', '', src, flags=re.S)
    for num, sid in mob.items():
        start = src.index(f'id="{sid}"'); end = src.index('</section>', start)
        cap_btn = src.rfind('<button class="replay"', start, end)
        src = src[:cap_btn] + jnav_for('m', num, mob) + src[cap_btn:]
    return add_css(src)

def inject_web(src, web, mob):
    src = re.sub(r'<!--jnav-->.*?<!--/jnav-->', '', src, flags=re.S)
    for num in sorted(web):
        b = src.index(f'class="browser" id="w{num}"')
        sec = src.rfind('<section class="shot">', 0, b)
        p_end = src.index('</p>', sec) + 4
        src = src[:p_end] + jnav_for('w', num, mob) + src[p_end:]
    return add_css(src)

def cards(mob):
    out = []
    for i, (title, who, steps, *kind) in enumerate(JOURNEYS):
        is_set = bool(kind)
        chips = []
        for label, mn, wn in steps:
            ml = f'<a class="lk m" href="mobile.html#{mob[mn]}">Mobile {mn:02d}</a>' if mn else '<span class="lk off">Desktop only</span>'
            wl = f'<a class="lk w" href="web.html#w{wn}">Web W{wn}</a>' if wn else '<span class="lk off">Mobile only</span>'
            chips.append(f'<div class="step"><b>{e(label)}</b><div class="lks">{ml}{wl}</div></div>')
        sep = '<span class="arr">·</span>' if is_set else '<span class="arr">→</span>'
        who_l = who + (' · any order' if is_set else '')
        out.append(f'<section class="flow" style="--i:{i}"><div class="fh"><span class="no">{i+1:02d}</span><div><h2>{e(title)}</h2><div class="who">{e(who_l)}</div></div></div><div class="steps">' + sep.join(chips) + '</div></section>')
    return '\n'.join(out)

def main():
    mpath, wpath, fpath = ROOT / 'mobile.html', ROOT / 'web.html', ROOT / 'workflows.html'
    msrc, wsrc, fsrc = mpath.read_text(), wpath.read_text(), fpath.read_text()
    mob, web = mobile_ids(msrc), web_ids(wsrc)
    errs = check(mob, web)
    if errs:
        print('Journey map problems:'); [print(' -', x) for x in errs]; sys.exit(1)
    mpath.write_text(inject_mobile(msrc, mob))
    wpath.write_text(inject_web(wsrc, web, mob))
    if '<!--cards-->' not in fsrc:
        s = fsrc.index('<section class="flow"'); t = fsrc.index('<div class="rules">')
        fsrc = fsrc[:s] + '<!--cards--><!--/cards-->\n  ' + fsrc[t:]
    fsrc = re.sub(r'<!--cards-->.*?<!--/cards-->', '<!--cards-->\n' + cards(mob) + '\n<!--/cards-->', fsrc, flags=re.S)
    fsrc = re.sub(r'<div class="ok">.*?</div>', f'<div class="ok">✓ All {len(mob)} mobile and {len(web)} desktop screens appear in a journey · every step exists in both versions except the admin dashboard (desktop only) · every screen links to its previous and next step</div>', fsrc, count=1, flags=re.S)
    fpath.write_text(fsrc)
    print(f'OK: {len(JOURNEYS)} journeys, {len(mob)} mobile screens, {len(web)} desktop screens')

if __name__ == '__main__':
    main()
