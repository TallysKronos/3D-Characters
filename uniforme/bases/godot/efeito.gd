extends Node3D
# Toca um efeito de golpe. Malha por forma, folha por elemento.
#   var e := Efeito.novo("explosao", "fogo"); add_child(e)           toca uma vez e some
#   Efeito.novo("bola", "agua", -1.0)                                fica no ar ate chamar acaba()
#   var m := Efeito.novo("circulo", "fogo", 1.8); m.scale *= 3.0     aviso: enche em 1,8 s, com 3 m de raio
# Scale = metros de raio. Para ligar ao relogio do golpe, ponha `solto = false` e chame mostra(t).
static var pasta := "res://efeitos/"
static var dados := {}
static var malhas := {}
static var folhas := {}
static var sombra: Shader
var forma := ""
var dura := 0.5
var hora := 0.0      # de 0 a 1
var vivo := 0.0      # segundos
var segura := false  # parado no cheio, com o miolo correndo
var solto := true
var aviso := false
var bate := 0.0
var _corpo: MeshInstance3D
var _mat: ShaderMaterial

static func novo(qual: String, elemento: String, segundos := 0.0) -> Node3D:
	var e: Node3D = load(pasta + "efeito.gd").new()
	e._monta(qual, elemento, segundos)
	return e

static func _malha(qual: String) -> Mesh:
	if not malhas.has(qual):
		var raiz: Node
		if ResourceLoader.exists(pasta + qual + ".glb"):
			raiz = load(pasta + qual + ".glb").instantiate()
		else: # fora do editor: le o arquivo direto
			var g := GLTFDocument.new()
			var s := GLTFState.new()
			g.append_from_file(pasta + qual + ".glb", s)
			raiz = g.generate_scene(s)
		malhas[qual] = raiz.find_children("*", "MeshInstance3D", true, false)[0].mesh
		raiz.free()
	return malhas[qual]

static func _folha(el: String) -> Texture2D:
	if not folhas.has(el):
		var arq := pasta + "folha_" + el + ".png"
		folhas[el] = load(arq) if ResourceLoader.exists(arq) else ImageTexture.create_from_image(Image.load_from_file(arq))
	return folhas[el]

func _monta(qual: String, el: String, segundos: float) -> void:
	if dados.is_empty():
		dados = JSON.parse_string(FileAccess.get_file_as_string(pasta + "efeitos.json"))
		sombra = load(pasta + "efeito.gdshader")
	forma = qual
	aviso = dados.formas[qual].has("aviso")
	segura = segundos < 0.0
	dura = segundos if segundos > 0.0 else maxf(0.5, dados.formas[qual].get("segundos", 1.0))
	var j: Dictionary = dados.elementos[el]
	_mat = ShaderMaterial.new()
	_mat.shader = sombra
	_mat.set_shader_parameter("folha", _folha(el))
	for i in 4:
		_mat.set_shader_parameter(["claro", "cor", "detalhe", "funda"][i], Color(j.cores[i]))
	for k in ["corre", "ondula", "rasga", "corpo", "brilho", "nucleo"]:
		_mat.set_shader_parameter(k, j[k])
	if qual == "abrigo": # vermelho e sempre perigo; verde-agua e sempre abrigo
		_mat.set_shader_parameter("perigo", Color("1fb8a0"))
		_mat.set_shader_parameter("cor", Color("2fd0b4"))
		_mat.set_shader_parameter("funda", Color("0d5a55"))
	_corpo = MeshInstance3D.new()
	_corpo.mesh = _malha(qual)
	_corpo.material_override = _mat
	_corpo.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_corpo.extra_cull_margin = 2.0
	add_child(_corpo)
	mostra(0.0)

func acaba() -> void:
	segura = false

func mostra(t: float) -> void:
	hora = clampf(t, 0.0, 1.0)
	_mat.set_shader_parameter("t", hora)
	_mat.set_shader_parameter("tempo", vivo)
	_mat.set_shader_parameter("bate", bate)
	var n: int = _corpo.mesh.get_blend_shape_count()
	if n == 0: return
	var c: Array = dados.chaves
	for i in n: # mistura so os dois instantes vizinhos
		var k: int = i + 1
		var p := 0.0
		if hora >= c[k - 1] and hora <= c[k]: p = (hora - c[k - 1]) / (c[k] - c[k - 1])
		elif k + 1 < c.size() and hora > c[k] and hora < c[k + 1]: p = 1.0 - (hora - c[k]) / (c[k + 1] - c[k])
		_corpo.set_blend_shape_value(i, p)

func _process(dt: float) -> void:
	vivo += dt
	if not solto: return
	if aviso and hora >= 1.0:
		bate += dt / 0.35
		if bate >= 1.0: queue_free()
		else: mostra(1.0)
		return
	var t := hora + dt / dura
	if segura: t = minf(t, 0.5)
	if t >= 1.0 and not aviso:
		queue_free()
		return
	mostra(t)
