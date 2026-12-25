# rosto e cores da mulher nova, partindo da cabeca da Kaela com todas as expressoes: bochecha e queixo cheios, sorriso de repouso, iris ambar, cabelo vinho com fundo coral
def _tinta(mat, f):
    for n in bpy.data.materials[mat].node_tree.nodes:
        if n.type == 'TEX_IMAGE': im = n.image; w, h = im.size; a = np.empty(w*h*4, 'f4'); im.pixels.foreach_get(a); a = a.reshape(-1, 4); a[:, :3] = f(a[:, :3], a[:, :3]@np.array([.3, .59, .11], 'f4')); n2 = bpy.data.images.new(mat+'_rubi', w, h, alpha=True); n2.pixels.foreach_set(a.ravel()); n2.update(); n2.pack(); n.image = n2
_rampa = lambda pts: lambda c, l: np.stack([np.interp(l, [p[0] for p in pts], [int(p[1][k:k+2], 16)/255 for p in pts]) for k in (0, 2, 4)], 1)
_tinta('Cabelo', _rampa([(.05, '33101E'), (.14, '561A2D'), (.22, '7C2540'), (.40, '96324F')])); _tinta('Mecha', _rampa([(.2, 'B4543F'), (.55, 'E87F63'), (.80, 'FF9A7C'), (1., 'FFC1A8')])); _tinta('iris', _rampa([(0, '2A1408'), (.20, '6B3410'), (.42, 'C77714'), (.62, 'F0A92C'), (.80, 'FFE08A'), (1., 'FFFFFF')]))
for _n, _c in (('Casco', ('5E1B30', '4A1526')), ('Touca', ('5E1B30', '4A1526')), ('Forro', ('3E1322', '3E1322'))): bpy.data.materials[_n]['claro'], bpy.data.materials[_n]['escuro'] = _c
for _n in bpy.data.materials['sobrancelha'].node_tree.nodes:
    if _n.type == 'EMISSION': _n.inputs[0].default_value = (.13, .024, .045, 1)
_g = lambda z, c, w: np.exp(-((z-c)/w)**2)
def _forma(p):
    q = p.copy(); x, y, z = p.T; f = 1+.09*_g(z, -.30, .40)+.23*_g(z, -.78, .30)+.25*_g(z, -.90, .16); pe = 1/(1+np.exp((z+1.13)/.05)); q[:, 0] = x*(f*(1-pe)+1.25*pe); fr = np.clip(-y/.8, 0, 1); q[:, 1] = (y-.05*_g(z, -.62, .28)*_g(np.abs(x), .42, .26)*fr)*(1-pe)+(y-.05)*1.15*pe+.05*pe; q[:, 2] = z+.06*_g(z, -1.0, .13)*fr*(1-pe); return q
for _o in [o for o in D if o.type == 'MESH' and o.name not in ('Corpo', 'Roupa') and not o.name.startswith(('Cabelo_', 'Touca', 'Forro', 'Casco', 'Presilha'))]:
    if _o.data.shape_keys:
        _k = _o.data.shape_keys.key_blocks; _b = np.array([c.co[:] for c in _k[0].data]); _s = 1.1*sum(np.array([c.co[:] for c in _k[n].data])-_b for n in ('mouthSmileLeft', 'mouthSmileRight') if n in _k) if len(_k) > 20 else 0*_b
        for k_ in _k: _v = np.array([c.co[:] for c in k_.data]); _v = _forma(_v+_s); k_.data.foreach_set('co', _v.astype('f4').ravel())
        _o.data.vertices.foreach_set('co', _forma(_b+_s).astype('f4').ravel())
    else: _o.data.vertices.foreach_set('co', _forma(pos(_o)).astype('f4').ravel())
    _o.data.update()
