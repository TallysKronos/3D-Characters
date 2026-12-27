"""vtuber/validar_vrm.py nos tamers de uniforme e nas fantasias. Aqui a boca e pintada na malha do rosto e nao existe a peca 'boca_dentro': so as linhas que medem essa peca ficam de fora; o resto roda igual.
uso: python valida.py arquivo.vrm ..."""
import sys, io, os, contextlib
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vtuber', 'validar_vrm.py'); L = open(f, encoding='utf8').read().split('\n')
S = [l for l in L if not l.startswith(('mb = next(', 'meio_ = vb', "ok(vao('jawOpen')"))]; assert len(L)-len(S) == 3, 'o validador mudou: rever as linhas da boca'
mau = 0
for a in sys.argv[1:]:
    sys.argv = [f, a]; o = io.StringIO(); c = 0
    with contextlib.redirect_stdout(o):
        try: exec(compile('\n'.join(S), f, 'exec'), dict(__name__='__main__', __file__=f))
        except SystemExit as e: c = e.code or 0
    t = o.getvalue().strip().split('\n'); mau += bool(c); print(os.path.basename(a), sum(x.startswith('ok') for x in t), 'ok |', t[-1]); [print('   ', x) for x in t if x and not x.startswith('ok') and x not in t[-3:]]
sys.exit(bool(mau))
