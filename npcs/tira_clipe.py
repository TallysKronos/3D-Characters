"""Tira clipes de um .glb pelo comeco do nome. uso: python npcs/tira_clipe.py modelo.glb carinho"""
import sys, json, struct
a, pre = sys.argv[1:3]; b = open(a, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20+n]); antes = len(j['animations'])
j['animations'] = [q for q in j['animations'] if not q['name'].startswith(pre)]; t = json.dumps(j, separators=(',', ':')).encode(); t += b' '*(-len(t) % 4); r = b[20+n:]
open(a, 'wb').write(struct.pack('<4sII', b'glTF', 2, 20+len(t)+len(r))+struct.pack('<I4s', len(t), b'JSON')+t+r); print(a, antes, '->', len(j['animations']), 'clipes')
