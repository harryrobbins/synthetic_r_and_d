import sys
def patch(path, extra):
    s = open(path).read()
    for k, v in extra.items():
        i = s.index(f'ov["{k}"] = (')
        j = s.index('\n)\n', i)
        s = s[:j] + f'\n    " {v}"' + s[j:]
    open(path, 'w').write(s)
