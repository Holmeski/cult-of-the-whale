import sys, os, re, glob, json, collections
sys.path.insert(0, os.path.dirname(__file__))
import luatab
# Run from anywhere: this file lives in AddOns/ZQuest_OpenXP2/tools, and OpenXP
# is installed next to it in AddOns/OpenXP.
HERE = os.path.dirname(os.path.abspath(__file__))
ADDON = os.path.dirname(HERE)
ADDONS = os.path.dirname(ADDON)
SRC = os.path.join(ADDONS, 'OpenXP', 'Guides')
DST = os.path.join(ADDON, 'Guides')
stats = collections.Counter(); unknown = collections.Counter()
GROUPS = {
 "OpenXP Leveling (Horde)": "OpenXP 2 Leveling (H)",
 "OpenXP Leveling (Alliance)": "OpenXP 2 Leveling (A)",
 "OpenXP Dungeons": "OpenXP 2 Dungeon Quests",
 "SoupEngine Dungeons (Horde)": "OpenXP 2 Dungeon Runs (H)",
 "SoupEngine Dungeons (Alliance)": "OpenXP 2 Dungeon Runs (A)",
 "SoupEngine Zones (Horde)": "OpenXP 2 New Zones (H)",
 "SoupEngine Zones (Alliance)": "OpenXP 2 New Zones (A)",
}
def num(v):
    if isinstance(v, float):
        s = ('%.2f' % v).rstrip('0').rstrip('.'); return s
    return str(v)
def txt(s):
    s = (s or '').replace('|cOXP_', '|cRXP_').replace('\n', ' ')
    return s.replace(']]', '] ]')
def race(o):
    return re.sub(r'\bScourge\b', 'Undead', o) if o else o
def filt(e):
    o = race(e.get('only')); return (' << ' + o) if o else ''
def split_hint(t):
    m = re.match(r'^(.*?)\s*\((.*)\)\s*$', t or '')
    return (m.group(1), m.group(2)) if m else (t, None)
def conds(when):
    out = []; drop = False
    for c in when or []:
        a = c['arr']; d = c['d']; k = a[0]; neg = d.get('neg')
        if k == 'removed': return None, True
        if k == 'onquest':
            ids = ','.join(str(q) for q in (d.get('quests', {}).get('arr') if d.get('quests') else [d.get('quest')]))
            out.append(('.isNotOnQuest ' if neg else '.isOnQuest ') + ids)
        elif k == 'turnedin':
            out.append(('.isQuestAvailable ' if neg else '.isQuestTurnedIn ') + str(d['quest']))
        elif k == 'complete':
            out.append(('.isQuestNotComplete ' if neg else '.isQuestComplete ') + str(d['quest']))
        elif k == 'available':
            out.append('.isQuestAvailable ' + str(d['quest']))
            if d.get('n'): out.append('.xp <%d,1' % d['n'])
        elif k == 'level':
            out.append(('.xp %d,1' if neg else '.xp <%d,1') % d['n'])
        elif k == 'money':
            out.append(('.money >%s' if neg else '.money <%s') % num(d['n'] / 10000.0))
        elif k == 'skill':
            out.append(('.skill %s,1,1' if neg else '.skill %s,<1,1') % d['name'])
        elif k == 'zone':
            out.append(('.zoneskip %s' if neg else '.zoneskip %s,1') % d['name'])
        elif k == 'has':
            out.append(('.itemcount %d,<%d' if neg else '.itemcount %d,%d') % (d['item'], d.get('n', 1)))
        elif k == 'knows':
            out.append(('.istrained %d' if neg else '.spellmissing %d') % d['spell'])
        elif k == 'group':
            out.append('.solo' if neg else '.group')
        else:
            unknown['cond:' + k] += 1; out.append('--oxp2 condition not converted: %s %s' % (k, json.dumps(d)))
    # one .solo / .group is enough
    seen = []; [seen.append(x) for x in out if x not in seen]
    return seen, False
def elem(e, opt_ok=True):
    a = e['arr']; d = e['d']; k = a[0]; f = filt(d); t = txt(d.get('text'))
    q = d.get('quest')
    skip = d.get('optional') or d.get('instead') or d.get('doneWith')
    qid = ('-%d' % q) if (q is not None and skip) else (str(q) if q is not None else '')
    if k == 'text': return ['>>' + t + f] if t else []
    if k == 'goto': return ['.goto %s,%s,%s%s' % (d['zone'], num(d['x']), num(d['y']), f)]
    if k == 'reach':
        r = (',' + num(d['radius'])) if d.get('radius') else ''
        return ['.goto %s,%s,%s%s%s%s' % (d['zone'], num(d['x']), num(d['y']), r, (' >>' + t) if t else '', f)]
    if k == 'accept': return ['.accept %d >>%s%s' % (q, t or 'Accept *quest*', f)]
    if k == 'turnin': return ['.turnin %s >>%s%s' % (qid, t or 'Turn in *quest*', f)]
    if k in ('complete', 'finish'):
        main, hint = split_hint(d.get('text'))
        out = ['.complete %s,%d%s --%s' % (qid, d.get('obj', 1), f, txt(main))]
        if hint: out.insert(0, '>>' + txt(hint) + f)
        return out
    if k == 'collect':
        main, hint = split_hint(d.get('text'))
        out = ['.collect %d,%d%s --%s' % (d['item'], d.get('count', 1), f, txt(main))]
        if hint: out.insert(0, '>>' + txt(hint) + f)
        return out
    if k == 'item': return ['.use %d >>%s%s' % (d['item'], t, f)]
    if k == 'target': return ['.target ' + d['name'] + f]
    if k == 'mob': return ['.mob ' + d['name'] + f]
    if k == 'xp': return ['.xp %d >>%s%s' % (d['level'], t or 'Reach level %d' % d['level'], f)]
    if k == 'train': return ['.trainer >>%s%s' % (t, f)]
    if k == 'fly': return ['.fly %s >>%s%s' % (d['name'], t, f)]
    if k == 'fp': return ['.fp %s >>%s%s' % (d['name'], t, f)]
    if k == 'home': return ['.home >>%s%s' % (t, f)]
    if k == 'zone': return ['.zone %s >>%s%s' % (d['name'], t, f)]
    unknown['el:' + k] += 1
    return ['--oxp2 not converted: %s %s' % (k, json.dumps(d))]
def is_optional_accept(e):
    a = e['arr']; d = e['d']
    return a and a[0] == 'accept' and (d.get('optional') or d.get('instead'))
def loc_of(e):
    d = e['d']; return (d.get('zone'), d.get('x'), d.get('y'))
def emit(head_only, cl, els, label=None, completewith=None, optional=False):
    # hoist a filter every element shares up to the step line
    onlys = {e['d'].get('only') for e in els if e['arr'][0] != 'text'}
    hoist = None
    if not head_only and len(onlys) == 1 and None not in onlys:
        hoist = onlys.pop()
    so = head_only or hoist
    lines = ['step' + ((' << ' + race(so)) if so else '')]
    if label: lines.append('    #label ' + label)
    if completewith: lines.append('    #completewith ' + completewith)
    if optional: lines.append('    #optional')
    lines += ['    ' + c for c in cl]
    last_goto = None; targets = set()
    for e in els:
        if hoist:
            e = {'arr': e['arr'], 'd': {k: v for k, v in e['d'].items() if k != 'only'}}
        k = e['arr'][0]
        key = (loc_of(e), e['d'].get('only'))
        if k == 'goto':
            if key == last_goto: continue
            last_goto = key
        if k == 'target':
            tk = (e['d'].get('name'), e['d'].get('only'))
            if tk in targets: continue
            targets.add(tk)
        lines += ['    ' + l for l in elem(e)]
    return lines
def convert_step(s, label, completewith):
    d = s['d']; els = [x for x in s['arr'] if isinstance(x, dict)]
    cl, removed = conds(d.get('when', {}).get('arr') if d.get('when') else [])
    if removed: return None
    only = d.get('only')
    goals = [e for e in els if e['arr'][0] in ('accept', 'turnin', 'complete', 'finish', 'collect', 'xp', 'reach', 'fly', 'fp', 'home', 'zone', 'train')]
    optacc = [e for e in els if is_optional_accept(e)]
    split = bool(optacc) and len(optacc) < len(goals)
    main = [e for e in els if not (split and is_optional_accept(e))]
    allopt = bool(optacc) and not split
    groups = [[]]
    if completewith is None:
        cur = None
        for e in main:
            if e['arr'][0] == 'goto':
                L = loc_of(e)
                if cur is not None and L != cur and any(x['arr'][0] not in ('text', 'goto') for x in groups[-1]):
                    groups.append([])
                cur = L
            groups[-1].append(e)
    else:
        groups = [main]
    blocks = []
    for i, g in enumerate(groups):
        blocks.append(emit(only, cl, g, label if i == 0 else None, completewith, allopt))
    stats['substeps'] += len(groups) - 1
    if split:
        loc = [e for e in els if e['arr'][0] in ('goto', 'target')]
        for e in optacc:
            ids = e['d'].get('instead', {}).get('arr') if e['d'].get('instead') else []
            extra = (['.isNotOnQuest ' + ','.join(map(str, ids)), '.isQuestAvailable ' + ','.join(map(str, ids))] if ids else [])
            # the place of this quest giver: the goto/target right before it
            idx = els.index(e); near = []
            for x in reversed(els[:idx]):
                if x['arr'][0] in ('goto', 'target'): near.insert(0, x)
                if x['arr'][0] == 'goto': break
            blocks.append(emit(only, cl + extra, near + [e], optional=True))
            stats['split_optional_accept'] += 1
    return blocks
def convert_guide(g, faction):
    d = g['d']; steps = d['steps']['arr']
    labels = {}
    for i, s in enumerate(steps, 1):
        if s['d'].get('along'):
            u = s['d'].get('until') or 0
            labels[min(u, len(steps))] = 'oxp%d' % min(u, len(steps))
    out = ['#forever', '#version %d' % (d.get('version') or 1)]
    out.append('<< ' + race(d.get('only') or faction))
    grp = GROUPS.get(d.get('group'), 'OpenXP 2 ' + (d.get('group') or ''))
    out.append('#group ' + grp)
    sub = (d.get('subgroup') or '').replace('OpenXP ', '')
    if sub: out.append('#subgroup ' + sub)
    out.append('#name ' + d['name'])
    if d.get('next'): out.append('#next ' + d['next'])
    out.append('')
    pending_label = None
    for i, s in enumerate(steps, 1):
        lab = labels.get(i)
        cw = None
        if s['d'].get('along'):
            u = min(s['d'].get('until') or 0, len(steps)); cw = 'oxp%d' % u if u > i else 'next'
        blocks = convert_step(s, lab or pending_label, cw)
        if blocks is None:
            stats['removed_steps'] += 1
            if lab: pending_label = lab
            continue
        pending_label = None
        stats['steps'] += 1
        for b in blocks: out.extend(b)
    return '\n'.join(out)
def convert_file(path):
    src = open(path, encoding='utf-8').read()
    t = luatab.parse_addguides(src)
    faction = t['d'].get('faction')
    rel = os.path.relpath(path, SRC)
    lic = '\n'.join(l for l in src.splitlines()[:9] if l.startswith('--'))
    head = ['-- ZQuest: OpenXP ' + openxp_version() + ' guide converted to ZQuest\'s guide format by tools/convert_openxp2.py.',
            '-- Source: OpenXP/Guides/' + rel.replace('\\', '/') + '. Original header below.', lic,
            'local faction = UnitFactionGroup("player")']
    if faction in ('Horde', 'Alliance'):
        head.append('if faction == "%s" then return end' % ('Alliance' if faction == 'Horde' else 'Horde'))
    head.append('local L = GetLocale() if L and RXP.enabledLocale[L] then return end')
    body = []
    for g in t['arr']:
        stats['guides'] += 1
        body.append('RXPGuides.RegisterGuide([[\n' + convert_guide(g, faction) + '\n]])\n')
    dst = os.path.join(DST, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(head) + '\n\n' + '\n'.join(body))
    return rel.replace('\\', '/')

# ---------------------------------------------------------------------------
# New zones woven into the 1-60 routes (asked for by Adam, December 2026).
# OpenXP keeps its new-zone guides (SoupEngine Zones) apart from its leveling
# route. Here each one joins its faction's leveling group and is linked into
# the #next chain after the first route guide that ends at or above the zone's
# middle level; the route then carries on where it left off. Zephra's Isle is
# left out: the 1-60 route already starts Skyborne there.
SKIP_FILES = ('SoupZone-ZephrasIsle.lua',)
def _levels(name):
    m = re.match(r'(\d+)-(\d+) ', name)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
def weave_new_zones():
    for fac, short in (('Horde', 'H'), ('Alliance', 'A')):
        lev_path = os.path.join(DST, 'Leveling', fac, 'PoleStar-01-60.lua')
        lev = open(lev_path, encoding='utf-8').read()
        chain = []  # (name, next) of the shared route, in file order
        for blk in re.findall(r'RegisterGuide\(\[\[(.*?)\]\]\)', lev, re.S):
            n = re.search(r'^#name (.*)$', blk, re.M).group(1)
            x = re.search(r'^#next (.*)$', blk, re.M)
            chain.append((n, x.group(1) if x else None))
        zones = []
        for path in sorted(glob.glob(os.path.join(DST, 'SoupEngine', fac, 'SoupZone-*.lua'))):
            if os.path.basename(path) in SKIP_FILES:
                continue
            z = open(path, encoding='utf-8').read()
            name = re.search(r'^#name (.*)$', z, re.M).group(1)
            a, b = _levels(name)
            mid = (a + b) // 2
            after = next((n for n, x in chain if _levels(n)[0] > 14 and _levels(n)[1] >= mid), None)
            if not after:
                continue
            zones.append((after, a, name, path))
        zones.sort(key=lambda t: ([n for n, _ in chain].index(t[0]), t[1]))
        by_after = collections.OrderedDict()
        for after, a, name, path in zones:
            by_after.setdefault(after, []).append((name, path))
        group = 'OpenXP 2 Leveling (%s)' % short
        for after, items in by_after.items():
            old_next = dict(chain)[after]
            names = [n for n, _ in items]
            # route guide -> first zone
            lev = re.sub(r'(#name %s\n(?:#[^\n]*\n)*?)#next %s\n' % (re.escape(after), re.escape(old_next or '')),
                         lambda m: m.group(1) + '#next %s\n' % names[0], lev, count=1)
            for i, (name, path) in enumerate(items):
                z = open(path, encoding='utf-8').read()
                z = re.sub(r'^#group .*$', '#group ' + group, z, count=1, flags=re.M)
                nxt = names[i + 1] if i + 1 < len(names) else old_next
                z = re.sub(r'^#next .*\n', '', z, flags=re.M)
                if nxt:
                    z = re.sub(r'^(#name .*)$', lambda m: m.group(1) + '\n#next ' + nxt, z, count=1, flags=re.M)
                open(path, 'w', encoding='utf-8', newline='\n').write(z)
                stats['woven_zones'] += 1
            print('%s: %s -> %s -> %s' % (fac, after, ' -> '.join(names), old_next))
        open(lev_path, 'w', encoding='utf-8', newline='\n').write(lev)

def openxp_version():
    toc = open(os.path.join(ADDONS, 'OpenXP', 'OpenXP.toc'), encoding='utf-8').read()
    m = re.search(r'^## Version:\s*(\S+)', toc, re.M)
    return m.group(1) if m else 'unknown'
TOC = """## Interface: 11509, 16001
## Title: ZQuest: OpenXP 2 Guides
## Notes: OpenXP's leveling (1-60), dungeon and new-zone guides for WoW Forever, for ZQuest
## Author: OpenXP contributors (guides), converted for ZQuest by Cult of the Whale
## Version: {ver}
## X-OpenXP-Version: {oxp}
## X-License: GPL-3.0 (see LICENSE and NOTICE.md)
## Category: Quests
## Dependencies: ZQuest

# Generated by tools/convert_openxp2.py from OpenXP {oxp}. Run it again after OpenXP updates.
{files}
"""
if __name__ == '__main__':
    import shutil
    oxp = openxp_version()
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    order = re.findall(r'file="([^"]+)"', open(os.path.join(SRC, 'Guides.xml')).read())
    order = [f for f in order if os.path.basename(f.replace('\\', '/')) not in SKIP_FILES]
    done = [convert_file(os.path.join(SRC, f.replace('\\', '/'))) for f in order]
    weave_new_zones()
    files = '\n'.join('Guides\\%s [AllowLoadGameType camelot]' % f.replace('/', '\\') for f in done)
    open(os.path.join(ADDON, 'ZQuest_OpenXP2.toc'), 'w', newline='\n').write(
        TOC.format(ver=oxp + '-zq', oxp=oxp, files=files))
    print('OpenXP', oxp, json.dumps(stats)); print('not converted:', dict(unknown))
