def proc(dados):
    r = []
    for i in dados:
        if i % 2 == 0:
            r.append(i*i)
    return r
