# trecho executado dentro do leve/animar.py: a corrida dos tamers de uniforme com cara de quem persegue, sem o sorriso
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uniforme', 'correr.py'), encoding='utf8').read(), 'uniforme/correr.py', 'exec'))
for q in CLIPES['correr'][0][1]: q['face'] = dict(browDownLeft=.85, browDownRight=.85, jawOpen=.20, mouthStretchLeft=.25, mouthStretchRight=.25); q['cab'] = (q['cab'][0], q['cab'][1]-3, q['cab'][2])
