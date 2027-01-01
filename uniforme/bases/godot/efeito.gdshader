shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_always, blend_mix, fog_disabled, shadows_disabled;
// Efeitos de golpe fluidos. A malha da o caminho; aqui a pincelada corre, ondula, rasga na beira e se desfaz.
// COLOR = (largura atras, largura na frente, tipo / 16, semente). UV2 = (atraso, medida).
uniform sampler2D folha : source_color, filter_linear, repeat_disable;
uniform vec3 claro : source_color = vec3(1.0);
uniform vec3 cor : source_color = vec3(0.5);
uniform vec3 detalhe : source_color = vec3(1.0);
uniform vec3 funda : source_color = vec3(0.2);
uniform vec3 perigo : source_color = vec3(0.9, 0.12, 0.10);
uniform float t = 0.5;      // 0 nasce, 0.5 cheio, 1 sumiu. No aviso: quanto ja encheu
uniform float tempo = 0.0;  // segundos, para o miolo correr mesmo com t parado
uniform float bate = 0.0;   // so no aviso: 0 a 1 depois que o golpe sai
uniform float corre = 1.0;  // pressa do miolo
uniform float ondula = 0.5; // quanto a pincelada balanca
uniform float rasga = 0.5;  // quanto a beira se desfia
uniform float corpo = 0.9;  // opacidade
uniform float brilho = 1.3; // passa de 1 para acender com o brilho do jogo
uniform float nucleo = 0.45;// largura do miolo claro
varying flat float tipo;
varying flat float semente;
varying vec3 rumo;
varying vec3 visto;

float sorte(vec2 p) { p = fract(p * vec2(127.34, 311.71)); p += dot(p, p + 34.23); return fract(p.x * p.y); }
float ruido(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
	return mix(mix(sorte(i), sorte(i + vec2(1, 0)), f.x), mix(sorte(i + vec2(0, 1)), sorte(i + vec2(1, 1)), f.x), f.y); }
float nuvem(vec2 p) { return ruido(p) * 0.6 + ruido(p * 2.1 + 7.3) * 0.28 + ruido(p * 4.3 + 1.7) * 0.12; }
float sorte3(vec3 p) { p = fract(p * vec3(0.1031, 0.1130, 0.0973)); p += dot(p, p.yzx + 33.33); return fract((p.x + p.y) * p.z); }
float ruido3(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * f * (f * (f * 6.0 - 15.0) + 10.0);
	return mix(mix(mix(sorte3(i), sorte3(i + vec3(1, 0, 0)), f.x), mix(sorte3(i + vec3(0, 1, 0)), sorte3(i + vec3(1, 1, 0)), f.x), f.y),
		mix(mix(sorte3(i + vec3(0, 0, 1)), sorte3(i + vec3(1, 0, 1)), f.x), mix(sorte3(i + vec3(0, 1, 1)), sorte3(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
float macio(vec3 d, float s, float sobe) { vec3 q = d * 1.25 + vec3(s * 31.0, s * 17.0 - sobe + 40.0, s * 23.0); return ruido3(q) * 0.72 + ruido3(q * 2.1 + 5.0) * 0.28; } // ondas largas em volume: sem emenda, sem quina
vec4 le(int a, vec2 q) { // repete espelhado, para nunca mostrar emenda
	q = 1.0 - abs(1.0 - mod(q, 2.0)); vec4 r = a == 0 ? vec4(20, 20, 480, 430) : a == 1 ? vec4(520, 20, 480, 430) : a == 2 ? vec4(20, 470, 480, 420) : vec4(520, 470, 480, 420);
	return texture(folha, (r.xy + 3.0 + q * (r.zw - 6.0)) / 1024.0); }
float firme(float d) { float w = max(fwidth(d), 0.0005); return clamp(0.5 - d / w, 0.0, 1.0); } // beira nitida em qualquer tamanho

void vertex() {
	tipo = floor(COLOR.b * 16.0 + 0.5); semente = COLOR.a; rumo = NORMAL; visto = normalize((MODELVIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
	float some = smoothstep(0.5, 1.0, t);
	if (tipo == 2.0 || tipo == 3.0 || tipo == 7.0) { // a fumaca ferve: o contorno nunca fica redondo nem parado
		float f = macio(NORMAL, semente, tempo * corre * 0.9) - 0.5;
		VERTEX += NORMAL * f * UV2.y * (tipo == 2.0 ? 0.55 : 0.30) * smoothstep(0.0, 0.25, t) * (1.0 - 0.6 * some);
	}
	POSITION = PROJECTION_MATRIX * (MODELVIEW_MATRIX * vec4(VERTEX, 1.0)); // como a faisca escreve POSITION, todos precisam escrever
	if (tipo == 6.0) { // faisca: sempre de frente para a camera
		float q = clamp((t - UV2.x) * 1.1, 0.0, 1.0), r = UV2.y * 1.9 * pow(sin(3.14159 * clamp(q * 0.92 + 0.08, 0.0, 1.0)), 0.7);
		float a = semente * 6.283 + (semente - 0.5) * (t * 4.0 + tempo * 1.2); vec2 c = (UV * 2.0 - 1.0) * r * length(MODEL_MATRIX[0].xyz);
		vec4 p = MODELVIEW_MATRIX * vec4(VERTEX, 1.0); p.xy += mat2(vec2(cos(a), sin(a)), vec2(-sin(a), cos(a))) * c; POSITION = PROJECTION_MATRIX * p;
	}
}
void fragment() {
	float u = UV.x, v = UV.y, s = semente, a = 1.0; vec3 c = cor; float luz = 1.0;
	if (tipo < 1.5 || tipo == 10.0) { // pincelada
		bool solta = tipo < 1.5; float q = solta ? max(0.04, t * 1.12 - UV2.x) : 0.42, k = tempo * corre, comp = UV2.y;
		float frente = solta ? 1.0 - pow(1.0 - clamp(q / 0.42, 0.0, 1.0), 2.4) : 1.0, cauda = solta ? pow(clamp((q - 0.40) / 0.62, 0.0, 1.0), 1.5) * 1.02 : 0.0;
		float x = clamp((v - cauda) / max(frente - cauda, 0.001), 0.0, 1.0), dentro = step(cauda, v) * step(v, frente);
		float gordo = solta ? clamp(q / 0.25, 0.2, 1.0) * (1.0 - 0.6 * smoothstep(0.5, 1.05, q)) : 1.0;
		bool gota = COLOR.g > 0.6; float ponta = gota ? 0.05 : COLOR.g, topo = 0.34 * (1.0 - COLOR.r);
		float perfil = x < topo ? mix(COLOR.r, 1.0, sin(1.5708 * x / max(topo, 0.001))) : mix(ponta, 1.0, pow(max(0.0, cos(1.5708 * (x - topo) / (1.0 - topo))), gota ? 1.9 : 1.15));
		if (gota) perfil = max(perfil, 0.42 * sqrt(max(0.0, 1.0 - pow((x - 0.90) / 0.09, 2.0))));
		perfil *= sqrt(clamp(x * comp / 0.9, 0.0, 1.0)); // comeco arredondado, sem corte reto
		float n = nuvem(vec2(v * comp * 0.32 - k * 2.6 + s * 37.0, u * 1.3 + s * 11.0)), fino = nuvem(vec2(v * comp * 0.9 - k * 4.2 + s * 13.0, u * 5.0 + s * 29.0));
		float mexe = solta ? ondula : ondula * 0.25, desf = solta ? rasga : rasga * 0.3;
		float y = (u * 2.0 - 1.0) * 1.35 + (n - 0.5) * mexe * smoothstep(0.0, 0.5, x) * 0.9;
		float larg = perfil * gordo * (1.0 - desf * 0.75 * smoothstep(0.30, 0.75, fino) * smoothstep(0.1, 0.9, x));
		float d = abs(y) / max(larg, 0.001), gasto = solta ? smoothstep(0.52, 1.08, q) : 0.0;
		a = firme(d - 1.0) * dentro * step(gasto * 1.12, fino + (1.0 - min(d, 1.0)) * 0.42 + 0.02);
		c = le(tipo == 0.0 ? 1 : 2, vec2(y * 0.5 + 0.5, v * comp * 0.16 - k * 0.8 + s * 2.0)).rgb;
		if (tipo == 0.0) { float m = nucleo * (0.65 + 0.8 * n) * (1.0 - 0.5 * x) * (1.0 - gasto); vec3 h = le(0, vec2(y * 0.5 + 0.5, v * comp * 0.12 - k)).rgb; float e = 1.0 - smoothstep(m, m + 0.05 + fwidth(d), d); c = mix(c, h, e); luz = mix(1.0, brilho, e); }
		else if (tipo == 10.0) { c = COLOR.r > 0.5 ? claro : mix(cor, claro, 0.35); }
		c = mix(c, funda, smoothstep(0.80, 0.84, d) * (tipo == 0.0 ? 0.75 : 0.35)); a *= tipo == 1.0 ? 0.85 : 1.0;
		if (tipo == 10.0) a *= 1.0 - bate;
	} else if (tipo == 2.0 || tipo == 3.0 || tipo == 7.0) { // fumaca, miolo e vazio
		vec3 r = normalize(rumo); float sobe = tempo * corre, n = macio(r, s, sobe * 1.1), some = tipo == 2.0 ? smoothstep(0.42, 0.98, t + (s - 0.5) * 0.12) : smoothstep(0.55, 0.95, t);
		vec3 o = normalize(visto); float l = dot(o, normalize(vec3(-0.35, 0.70, 0.55))) * 0.42 + 0.46 + (n - 0.5) * 0.7 - some * 0.55;
		vec3 quente = mix(claro, detalhe, 0.35); // a fumaca usa as cores puras: risco de folha em bola parece pedra
		float w = fwidth(l) + 0.02; c = mix(funda, cor, smoothstep(0.24 - w, 0.24 + w, l)); c = mix(c, mix(cor, detalhe, 0.75), smoothstep(0.47 - w, 0.47 + w, l)); c = mix(c, quente, smoothstep(0.70 - w, 0.70 + w, l)); luz = mix(1.0, brilho, smoothstep(0.70, 0.80, l) * 0.6);
		if (tipo == 3.0) { c = mix(mix(cor, quente, 0.35), quente, smoothstep(0.34 - w, 0.34 + w, l)); luz = brilho; }
		if (tipo == 7.0) { c = mix(funda * 0.45, cor, smoothstep(0.80 - w, 0.80 + w, l)); luz = 1.0; }
		float g = n * 1.15 - 0.10 - some * 1.05; a = firme(-g); c = mix(c, mix(detalhe, claro, 0.35), (1.0 - smoothstep(0.02, 0.07, g)) * step(0.02, some)); // a beira do rasgo acende
		if (tipo == 2.0) a *= mix(1.0, 0.72, smoothstep(0.25, 0.6, t));
	} else if (tipo == 4.0) { // pedra, gelo, raiz
		vec3 r = normalize(rumo); float n = nuvem(vec2(u * 6.0 + s * 9.0, v * 3.0 + s * 7.0)), l = dot(visto, normalize(vec3(-0.62, 0.30, 0.55))) * 0.5 + 0.5 + (n - 0.5) * 0.22 + v * 0.10, w = fwidth(l) + 0.01;
		c = mix(funda, le(1, vec2(u * 2.0, v + s)).rgb, smoothstep(0.34 - w, 0.34 + w, l)); c = mix(c, le(0, vec2(u * 2.0, v + s)).rgb, smoothstep(0.70 - w, 0.70 + w, l)); luz = mix(1.0, brilho, smoothstep(0.7, 0.8, l) * 0.6);
		float g = n + v * 0.25 + 0.05 - smoothstep(0.66, 1.0, t) * 1.35; a = firme(-g); c = mix(c, claro, 1.0 - smoothstep(0.02, 0.06, g));
	} else if (tipo == 5.0) { // favo do escudo
		vec2 p = (UV - 0.5) * 2.0; float g = COLOR.r * 1.5708; vec2 h = abs(mat2(vec2(cos(g), sin(g)), vec2(-sin(g), cos(g))) * p); float d = mix(max(h.x, dot(h, vec2(0.5, 0.866))), length(p), 0.50) / 0.86;
		float onda = sin(tempo * corre * 2.2 + 3.0 + s * 9.0) * 0.5 + 0.5, n = nuvem(p * 1.1 + vec2(s * 9.0, -tempo * corre * 0.6)), some = smoothstep(0.52, 1.0, t + (s - 0.5) * 0.28);
		d /= max(0.02, 1.0 - some * some * 0.95); d += (n - 0.5) * 0.10; // cada favo some encolhendo, um depois do outro
		float beira = smoothstep(0.62, 0.80, d), veu = smoothstep(0.50, 0.60, n + 0.10 * onda);
		c = mix(mix(cor, detalhe, 0.35 + 0.35 * veu), claro, beira); luz = mix(1.0, brilho, beira);
		a = firme(d - 1.0) * mix(0.30 + 0.16 * veu + 0.10 * onda, 0.95, beira) * (1.0 - smoothstep(0.75, 1.0, some));
	} else if (tipo == 6.0) { // faisca
		vec4 f = le(3, UV); a = smoothstep(0.45, 0.55, f.a); c = f.rgb; luz = brilho; if (t <= UV2.x + 0.01) a = 0.0;
	} else if (tipo == 8.0) { // fundo do aviso: o enchimento e o relogio
		vec2 p = UV * 2.0 - 1.0; float e = UV2.y, n = nuvem(p * 3.0 + vec2(0.0, tempo * 0.5)), m = nuvem(vec2(e * 5.0 - tempo * 2.4, atan(p.y, p.x) * 2.0) + n), cheio = t + (n - 0.5) * 0.16 * smoothstep(0.0, 0.1, t) * (1.0 - t) * 1.6, d = e - cheio;
		c = mix(mix(funda, cor, 0.35), mix(funda, cor, 0.75), smoothstep(0.50, 0.54, n)); a = 0.55;
		float f = t >= 1.0 ? 1.0 : firme(d); vec3 q = mix(perigo, mix(perigo, vec3(1.0, 0.85, 0.6), 0.45), smoothstep(0.56, 0.60, m)); c = mix(c, q, f); a = mix(a, 0.88, f);
		if (t < 1.0) { float l = f * smoothstep(0.07, 0.02, -d); c = mix(c, vec3(1.0, 0.93, 0.8), l); luz = mix(1.0, brilho, l); }
		c = mix(c, vec3(1.0), (1.0 - smoothstep(0.0, 0.35, bate)) * step(0.001, bate)); a *= step(bate * 1.15, n + 0.12);
	} else { c = vec3(1.0, 0.97, 0.90); luz = brilho; a = 1.0 - smoothstep(0.3, 0.9, bate); } // limite: exato, sem enfeite
	a *= tipo >= 8.0 ? 1.0 : corpo; if (a < 0.02) discard;
	ALBEDO = c * luz; ALPHA = a;
}
