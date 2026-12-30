// Ciano fantasma do Breuivo: translúcido, neon e cintilante. Escrito para three.js; T = módulo do three.
// fantasma(T, malha, contorno, dados) separa a faixa anotada em material.extras.fantasma e devolve { tempo(segundos), forca(0 a 1), livre() }.
// malha e contorno são SkinnedMesh com a mesma lista de triângulos. O contorno preto não passa pelo fantasma.
const COMUM = `
uniform float fTempo, fOpaco, fBrilho, fPulso, fForca;
float fCiano(vec3 linear) { vec3 c = pow(max(linear, vec3(0.0)), vec3(1.0 / 2.2)); return clamp((min(c.g, c.b) - c.r - .18) / .22, 0.0, 1.0); }
float fAcaso(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float fRuido(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(fAcaso(i), fAcaso(i + vec3(1,0,0)), f.x), mix(fAcaso(i + vec3(0,1,0)), fAcaso(i + vec3(1,1,0)), f.x), f.y), mix(mix(fAcaso(i + vec3(0,0,1)), fAcaso(i + vec3(1,0,1)), f.x), mix(fAcaso(i + vec3(0,1,1)), fAcaso(i + vec3(1,1,1)), f.x), f.y), f.z); }
float fPisca() { return .84 + .16 * sin(fTempo * fPulso * 2.0) * sin(fTempo * fPulso * 3.7 + 1.3); }
`;
export function fantasma(T, malha, contorno, d) {
  const U = { fTempo: { value: 0 }, fOpaco: { value: d.opaco }, fBrilho: { value: d.brilho }, fPulso: { value: d.pulso }, fForca: { value: 1 } }, G = malha.geometry, total = G.index.count, tudo = [], fora = [];
  const corta = (ini, conta) => { const g = new T.BufferGeometry(); for (const k in G.attributes) g.setAttribute(k, G.attributes[k]); g.morphAttributes = G.morphAttributes; g.morphTargetsRelative = G.morphTargetsRelative; g.setIndex(G.index); g.setDrawRange(ini, conta); g.boundingSphere = G.boundingSphere; tudo.push(g); return g; };
  const corpo = corta(0, d.inicio), alma = corta(d.inicio, d.conta), velha = [malha.geometry, contorno?.geometry]; malha.geometry = corpo; if (contorno) contorno.geometry = corta(0, d.contorno ?? d.inicio);
  const gancho = (mat, chave, muda) => { const antes = mat.onBeforeCompile, k0 = mat.customProgramCacheKey?.() ?? ''; mat.onBeforeCompile = (s, r) => { antes?.call(mat, s, r); Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 fPos;').replace('#include <begin_vertex>', '#include <begin_vertex>\nfPos = position;'); muda(s); }; mat.customProgramCacheKey = () => k0 + chave; mat.needsUpdate = true; };
  // O olho, que fica no corpo opaco, só acende.
  gancho(malha.material, 'olho-neon', s => { s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 fPos;' + COMUM).replace('#include <opaque_fragment>', 'outgoingLight = mix(outgoingLight, diffuseColor.rgb * (1.0 + .35 * fBrilho * fPisca()), fCiano(diffuseColor.rgb) * fForca);\n#include <opaque_fragment>'); });
  // O halo afina onde a peça afina: a menor aresta de cada ponto diz a grossura.
  { const P = G.attributes.position, I = G.index, mapa = new Map(), key = i => `${Math.round(P.getX(i) * 2000)},${Math.round(P.getY(i) * 2000)},${Math.round(P.getZ(i) * 2000)}`, a = new Float32Array(P.count);
    for (let i = d.inicio; i < d.inicio + d.conta; i += 3) for (const [p, q] of [[0, 1], [1, 2], [2, 0]]) { const u = I.getX(i + p), v = I.getX(i + q), l = Math.hypot(P.getX(u) - P.getX(v), P.getY(u) - P.getY(v), P.getZ(u) - P.getZ(v)); if (l > 1e-4) for (const w of [u, v]) { const k = key(w); mapa.set(k, Math.min(mapa.get(k) ?? 9, l)); } }
    for (let i = 0; i < P.count; i++) a[i] = Math.min(1, (mapa.get(key(i)) ?? 0) / .016); alma.setAttribute('grosso', new T.BufferAttribute(a, 1)); }
  const novo = (geo, mat, ordem) => { const m = new T.SkinnedMesh(geo, mat); if (malha.morphTargetInfluences) { m.morphTargetInfluences = malha.morphTargetInfluences; m.morphTargetDictionary = malha.morphTargetDictionary; } m.bind(malha.skeleton, malha.bindMatrix); m.frustumCulled = malha.frustumCulled; m.boundingSphere = malha.boundingSphere; m.renderOrder = ordem; malha.parent.add(m); fora.push(m); return m; };
  // 1: só profundidade, para a chama não mostrar o próprio avesso. 2: a cor. 3: o halo.
  const fundo = new T.MeshBasicMaterial({ colorWrite: false, side: T.DoubleSide });
  const cor = new T.MeshBasicMaterial({ map: malha.material.map, transparent: true, depthWrite: false, side: T.DoubleSide });
  gancho(cor, 'alma', s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 fNor, fVis; attribute vec3 soft;').replace('#include <project_vertex>', `#include <project_vertex>
  { vec3 objectNormal = soft; mat4 bS = bindMatrixInverse * (skinWeight.x * getBoneMatrix(skinIndex.x) + skinWeight.y * getBoneMatrix(skinIndex.y) + skinWeight.z * getBoneMatrix(skinIndex.z) + skinWeight.w * getBoneMatrix(skinIndex.w)) * bindMatrix; fNor = normalMatrix * (bS * vec4(objectNormal, 0.0)).xyz; fVis = -mvPosition.xyz; }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 fPos, fNor, fVis;' + COMUM).replace('#include <opaque_fragment>', `float k = fCiano(diffuseColor.rgb), beira = 1.0 - abs(dot(normalize(fNor), normalize(fVis))); float aro = smoothstep(.50, .78, beira);
  float onda = fRuido(vec3(fPos.xz * 9.0, fPos.y * 7.0 - fTempo * 1.1)), veu = smoothstep(.42, .60, onda);
  vec3 g = floor(fPos * 42.0); float sorte = fAcaso(g), faisca = step(.93, sorte) * pow(max(0.0, sin(fTempo * (2.0 + 3.0 * sorte) + sorte * 90.0)), 14.0) * (1.0 - smoothstep(.18, .42, length(fract(fPos * 42.0) - .5)));
  vec3 neon = mix(diffuseColor.rgb * mix(vec3(.80, 1.08, 1.16), vec3(1.6, 1.22, 1.16), veu), vec3(.70, 1.0, 1.0), max(aro * .9, faisca)) * (1.0 + .35 * fBrilho * fPisca());
  float a = clamp(mix(fOpaco * .74, fOpaco * 1.12, veu) * fPisca() + aro * .55 + faisca, 0.0, .96);
  outgoingLight = mix(diffuseColor.rgb * .92, neon, k); diffuseColor.a = mix(1.0, a, k * fForca);
#include <opaque_fragment>`);
  });
  const halos = [[.010, .42], [.020, .26], [.031, .17], [.043, .10]].map(([larga, forte]) => new T.ShaderMaterial({ uniforms: { ...U, map: { value: malha.material.map }, larga: { value: larga }, forte: { value: forte } }, transparent: true, depthWrite: false, side: T.BackSide, blending: T.AdditiveBlending, vertexShader: `attribute vec3 soft; attribute float grosso; uniform float larga; varying vec3 fNor, fVis; varying vec2 fUv;
#include <common>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
void main() { vec3 objectNormal = soft;
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <begin_vertex>
#include <morphtarget_vertex>
#include <skinning_vertex>
  vec4 p = modelViewMatrix * vec4(transformed, 1.0); fNor = normalize(normalMatrix * objectNormal); p.xyz += fNor * larga * grosso * min(1.0, length(objectNormal)); fVis = -p.xyz; fUv = uv; gl_Position = projectionMatrix * p; }`, fragmentShader: `varying vec3 fNor, fVis; varying vec2 fUv; uniform sampler2D map; uniform float forte;${COMUM}
void main() { float k = fCiano(texture2D(map, fUv).rgb), f = pow(clamp(abs(dot(normalize(fNor), normalize(fVis))) * 1.5, 0.0, 1.0), 1.6); gl_FragColor = vec4(vec3(.02, .66, .95) * fBrilho * fPisca(), f * forte * k * fForca); }` }));
  novo(alma, fundo, 1); novo(alma, cor, 3); halos.forEach(h => novo(alma, h, 2));
  return { tempo(t) { U.fTempo.value = t; }, forca(v) { U.fForca.value = v; }, livre() { malha.geometry = velha[0]; if (contorno) contorno.geometry = velha[1]; fora.forEach(m => m.removeFromParent()); [fundo, cor, ...halos].forEach(m => m.dispose()); tudo.forEach(g => g.dispose()); } };
}
