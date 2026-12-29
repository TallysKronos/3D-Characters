"""De que material e cada peca de cada set. set_(nome) devolve o set com os materiais; set_(nome, True) devolve a versao lisa, de uma cor e uma sombra.
Cada regra vale para o comeco do nome da peca (primeiro) ou do tipo (depois do |). 'nada' = fica so a cor."""
import importlib, types
from materia import *
R = dict(
 pastor=('elmo:casco mascara:couro orelha:couro la:la gola:couro tronco:tronco manga:manga bacia:tecido perna:calca omb:la omc:la fivela:la borla:tecido manto:tecido painel:tecido lado:tecido lad2:tecido bico:tecido fralda:tecido cauda:tecido forro:tecido asa:membrana mao:couro tubo:couro punho:couro bota:couro cano:couro', 'ouro:ouro chifre:ouro sola:liso noite:nada fio:nada verm:tecido'),
 vitarraia=('garra:osso tronco:tronco manga:manga bacia:tecido perna:calca gola:couro fol:folha fa:folha fb:folha asa_t:laca asa:folha pt:folha ponta:folha cauda:tecido mao:couro punho:couro antena:laca bota:couro cano:cano', 'ouro:ouro sola:liso noite:nada'),
 brasalvor=('elmo:casco juba:pelo gola:couro tronco:tronco manga:manga bacia:tecido perna:calca aba:tecido barriga:tecido faixa:tecido no:tecido ponta:tecido punho_e:couro ombreira:casco mao:couro tubo:couro cano:cano casco:couro gema:laca', 'ouro:ouro joelho:ouro noite:nada casco:couro'),
 umbrasol=('elmo:casco juba:pelo gola:couro tronco:tronco manga:manga bacia:tecido perna:calca saia_f:ouro saia_l:ouro tapa_f:ouro saia:tecido tapa:tecido corda:tecido laco:tecido no:tecido ponta:tecido mao:couro tubo:couro cano:couro bota:couro dedo:couro asa_i:ouro asa_:seda', 'ouro:ouro mag:seda noite:nada gema:nada preto:nada'),
 ferruguelra=('bolsa_v:nada bolsa:couro gola:couro tronco:tronco manga:manga punho:metal bacia:tecido perna:calca', 'ouro:ouro broca:ouro disco:ouro elmo:metal cobre:metal ferrugem:metal escama:metal dedos:metal membrana:seda pano:couro sola:nada noite:nada faceta:gema'),
 ceralume=('sola:liso manga:manga bacia:tecido perna:calca punho:tecido', 'ouro:ouro cera:cera elmo:cera tronco:cera gola:cera pe:cera pena:pelo asa:seda vidro:nada noite:nada'))
def acha(nome, tipo, r):
    n, t = [[x.split(':') for x in q.split()] for q in r]
    for k, m in sorted(t, key=lambda x: -len(x[0])):
        if tipo == k and m in ('ouro', 'nada') and not nome.startswith('sola'): return m       # ouro e fundo valem pelo tipo, seja qual for o nome
    for L, v in ((n, nome), (t, tipo)):
        c = [x for x in L if v.startswith(x[0])]
        if c: return max(c, key=lambda x: len(x[0]))[1]
    return 'laca'
def set_(st, liso=False):
    S = importlib.import_module(st)
    if hasattr(S, 'MATERIAIS'): R.setdefault(st, S.MATERIAIS)       # os sets de pano trazem a tabela no proprio arquivo
    if liso or (st != 'basalto' and st not in R): return S
    if st == 'basalto': return importlib.import_module('basalto_mat')
    class Pinta(Materia, S.Pinta):
        def __init__(s, M):
            S.Pinta.__init__(s, M); s.R = getattr(s, 'R', None) or Regua(M); s.geo = getattr(s, 'geo', {})
    for k, f in NOMES.items():
        if not hasattr(S.Pinta, k): setattr(Pinta, k, f)
    def marca(L, M, P):
        for p in L: p.tipo = f'{p.tipo}@{acha(p.nome, p.tipo, R[st])}'
        return L
    d = dict(vars(S)); d.update(Pinta=Pinta, TEX={**dict(capacete=1024, calca=1024, luvas=1024, botas=1024), **getattr(S, 'TEX', {})}, PECAS={k: com_mapa(f, marca) for k, f in S.PECAS.items()}); return types.SimpleNamespace(**d)
