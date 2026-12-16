import re
TOK = re.compile(r'''\s+|--\[\[.*?\]\]|--[^\n]*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?|[A-Za-z_][A-Za-z_0-9]*|\[|\]|\{|\}|=|,|;|\.\.\.|\(|\)|[^\s]''', re.S)
def unq(s):
    q=s[0]; s=s[1:-1]
    return re.sub(r'\\(.)', lambda m: {'n':'\n','t':'\t'}.get(m.group(1), m.group(1)), s)
def tokens(src):
    out=[]
    for m in TOK.finditer(src):
        t=m.group(0)
        if t.isspace() or t.startswith('--'): continue
        out.append(t)
    return out
class P:
    def __init__(s,toks,i): s.t=toks; s.i=i
    def peek(s,k=0): return s.t[s.i+k]
    def nxt(s): v=s.t[s.i]; s.i+=1; return v
    def value(s):
        t=s.nxt()
        if t=='{': return s.table()
        if t[0] in '"\'': return unq(t)
        if t=='true': return True
        if t=='false': return False
        if t=='nil': return None
        if re.match(r'-?\d',t): return float(t) if ('.' in t or 'e' in t.lower()) else int(t)
        raise ValueError('bad token %r at %d'%(t,s.i))
    def table(s):
        arr=[]; d={}
        while True:
            t=s.peek()
            if t=='}': s.nxt(); break
            if t=='[' :
                s.nxt(); k=s.value(); assert s.nxt()==']'; assert s.nxt()=='='; d[k]=s.value()
            elif re.match(r'[A-Za-z_]',t) and s.peek(1)=='=' and t not in('true','false','nil'):
                s.nxt(); s.nxt(); d[t]=s.value()
            else:
                arr.append(s.value())
            if s.peek() in (',',';'): s.nxt()
        return {'arr':arr,'d':d}
def parse_addguides(src):
    toks=tokens(src)
    i=toks.index('AddGuides')
    assert toks[i+1]=='(' and toks[i+2]=='{'
    p=P(toks,i+3); return p.table()
