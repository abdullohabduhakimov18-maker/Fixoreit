"""Conservative unused-CSS remover for the minified site.css.
A selector is dropped only when it needs a class or id that appears in no page and nowhere in site.js
(any word in the script counts, so classes the script adds are kept). :not()/:is()/:where()/:has() contents
are ignored, @keyframes/@font-face are always kept, and an at-rule left empty is removed."""
import re, html as _h

def known_tokens(pages, scripts):
    k = set()
    for p in pages:
        t = open(p, encoding='utf-8').read()
        for v in re.findall(r'\b(?:class|id)="([^"]*)"', t): k.update(v.split())
        k.update(re.findall(r'[A-Za-z_][\w-]*', t))   # words in inline JSON / scripts too
    for s in scripts:
        k.update(re.findall(r'[A-Za-z_][\w-]*', open(s, encoding='utf-8').read()))
    return k

def _split_top(s, ch=','):
    out, depth, cur, q = [], 0, '', None
    for c in s:
        if q:
            cur += c
            if c == q: q = None
            continue
        if c in '"\'': q = c
        elif c in '([': depth += 1
        elif c in ')]': depth -= 1
        if c == ch and depth == 0: out.append(cur); cur = ''
        else: cur += c
    out.append(cur); return out

def _strip_fn(sel):
    # remove contents of functional pseudo-classes and attribute selectors
    out, i = '', 0
    while i < len(sel):
        m = re.match(r':(?:not|is|where|has|nth-[a-z-]+|lang|dir)\(', sel[i:])
        if m or sel[i] == '[':
            depth, j = 0, i
            while j < len(sel):
                if sel[j] in '([': depth += 1
                elif sel[j] in ')]':
                    depth -= 1
                    if depth == 0: break
                j += 1
            i = j + 1; continue
        out += sel[i]; i += 1
    return out

def _needed(sel):
    s = _strip_fn(sel)
    return re.findall(r'[.#](-?[_A-Za-z][\w-]*)', s)

def _block_end(css, i):
    """css[i] == '{' ; return index of matching '}'"""
    depth, q = 0, None
    while i < len(css):
        c = css[i]
        if q:
            if c == '\\': i += 2; continue
            if c == q: q = None
        elif c in '"\'': q = c
        elif c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: return i
        i += 1
    return len(css) - 1

def purge(css, known):
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i); k = css.find(';', i)
        if j < 0: out.append(css[i:]); break
        if css[i] == '@' and 0 <= k < j:            # @import / @charset ;
            out.append(css[i:k + 1]); i = k + 1; continue
        head = css[i:j]; e = _block_end(css, j); body = css[j + 1:e]
        h = head.strip()
        if h.startswith('@'):
            name = h.split()[0].split('(')[0]
            if name in ('@media', '@supports', '@container', '@layer') and '{' in body:
                inner = purge(body, known)
                if inner.strip(): out.append(head + '{' + inner + '}')
            else:
                out.append(head + '{' + body + '}')
        else:
            keep = [s for s in _split_top(head) if all(t in known for t in _needed(s))]
            if keep: out.append(','.join(keep) + '{' + body + '}')
        i = e + 1
    return ''.join(out)
