extends Node3D
# Bancada de video: `elementos` mostra os nove, cada um com a sua sequencia; `formas` mostra as 28 formas.
const Efeito := preload("res://efeitos/efeito.gd")
var qual := "elementos"
var postos: Array = []
var relogio := 0.0
var paginas: Array = []
var pagina := 0
var dura_pagina := 4.0
var cena := Node3D.new()
var cam := Camera3D.new()

func _ready() -> void:
	for a in OS.get_cmdline_user_args(): qual = a
	var amb := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color("59657f")
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color("c9d2e6")
	e.ambient_light_energy = 0.9
	e.glow_enabled = true
	e.glow_hdr_threshold = 1.15
	e.glow_intensity = 0.55
	amb.environment = e
	add_child(amb)
	var chao := MeshInstance3D.new()
	chao.mesh = PlaneMesh.new()
	chao.mesh.size = Vector2(90, 90)
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = Color("6f7d8f")
	chao.material_override = m
	add_child(chao)
	add_child(cam)
	add_child(cena)
	var d: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://efeitos/efeitos.json"))
	if qual == "elementos": # tres por vez
		for el in d.elementos:
			var g := paginas.size() - 1
			if g < 0 or paginas[g].size() == 3:
				paginas.append([])
				g += 1
			paginas[g].append([Vector3((paginas[g].size() - 1) * 3.7, 0, 0), el, d.elementos[el].golpes, el, true])
		dura_pagina = 4.6
		cam.fov = 20
		cam.look_at_from_position(Vector3(0, 6.2, 13.4), Vector3(0, .95, .3))
	else: # sete por vez
		var els: Array = d.elementos.keys()
		var i := 0
		for f in d.formas:
			var el: String = els[(i * 4) % 9]
			for x in els:
				if d.elementos[x].golpes.has(f): el = x
			el = {"domo": "agua", "broquel": "eletrico", "explosao": "fogo"}.get(f, el)
			if i % 7 == 0: paginas.append([])
			var k := i % 7
			paginas[-1].append([Vector3((k - 1.5) * 3.5, 0, -2.0) if k < 4 else Vector3((k - 5) * 3.9, 0, 2.0), el, [f], f, false])
			i += 1
		dura_pagina = 4.2
		cam.fov = 22.5
		cam.look_at_from_position(Vector3(0, 10.5, 15.5), Vector3(0, .75, .2))
	vira(0)

func vira(n: int) -> void:
	pagina = n
	for c in cena.get_children(): c.queue_free()
	postos.clear()
	for p in paginas[n]: posto(p[0], p[1], p[2], p[3], p[4])

func posto(onde: Vector3, el: String, golpes: Array, nome: String, alvo: bool) -> void:
	if alvo and FileAccess.file_exists("res://alvo.glb.bin"):
		var g := GLTFDocument.new()
		var s := GLTFState.new()
		g.append_from_buffer(FileAccess.get_file_as_bytes("res://alvo.glb.bin"), "", s)
		var b: Node3D = g.generate_scene(s)
		b.position = onde
		b.rotation.y = .6
		cena.add_child(b)
	var l := Label3D.new()
	l.text = nome
	l.font_size = 64
	l.pixel_size = .0045
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.outline_size = 18
	l.position = onde + Vector3(0, .15, 1.9 if alvo else 1.45)
	cena.add_child(l)
	postos.append({"onde": onde, "el": el, "golpes": golpes, "vez": 0, "falta": .1, "voa": null})

func _process(dt: float) -> void:
	relogio += dt
	if int(relogio / dura_pagina) >= paginas.size():
		get_tree().quit()
		return
	if int(relogio / dura_pagina) != pagina: vira(int(relogio / dura_pagina))
	for p in postos:
		p.falta -= dt
		if p.voa and is_instance_valid(p.voa) and p.golpes.size() > 1:
			p.voa.position += Vector3(0, 0, -4.6 * dt)
		if p.falta > 0: continue
		var f: String = p.golpes[p.vez % p.golpes.size()]
		p.vez += 1
		var info: Dictionary = Efeito.dados.formas[f] if Efeito.dados else {}
		var solto: bool = f in ["bola", "lanca", "lua", "trio"]
		var n: Node3D = Efeito.novo(f, p.el, 1.6 if info.get("aviso", false) or f in ["circulo", "anel", "cone", "linha", "cruz", "abrigo"] else 0.9 if solto else 0.0)
		n.position = p.onde + Vector3(0, .05, 0)
		if f in ["bola", "lanca", "lua", "trio", "corte", "fita", "arranque", "estrela", "xis", "broquel"]: n.position.y = .95
		if p.golpes.size() > 1:
			if solto: n.position += Vector3(0, 0, 3.2)
			if f in ["estrela", "xis", "explosao"]: n.position += Vector3(0, .6 if f == "explosao" else 0., .7)
		elif f in ["bola", "lanca", "trio", "fita", "arranque"]: n.rotation.y = .9
		if f == "explosao" and p.golpes.size() == 1: n.position.y = .8
		if f == "linha": n.scale *= .8; n.position.z += 1.2
		if f in ["estrela", "xis", "broquel"]: n.rotation.y = PI
		cena.add_child(n)
		p.voa = n if solto else null
		p.falta = .62 if solto and p.golpes.size() > 1 else n.dura + (.45 if n.aviso else .30)
