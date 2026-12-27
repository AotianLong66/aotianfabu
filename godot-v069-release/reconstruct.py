import json,hashlib,pathlib,sys
base=pathlib.Path(sys.argv[1]).read_bytes();p=pathlib.Path(sys.argv[2]);output=pathlib.Path(sys.argv[3])
m=json.loads((p/'delta.json').read_text());literal=(p/'literal.bin').read_bytes()
assert hashlib.sha256(base).hexdigest()==m['base_sha']
assert m['target_size']<=512*1024*1024
with output.open('wb') as f:
 for k,o,n in m['ops']:
  assert k in ('base','literal') and isinstance(o,int) and isinstance(n,int) and o>=0 and n>=0
  source=base if k=='base' else literal
  assert o+n<=len(source)
  f.write(source[o:o+n])
assert output.stat().st_size==m['target_size'] and hashlib.sha256(output.read_bytes()).hexdigest()==m['target_sha']
print('RECONSTRUCT_VERIFIED',output.stat().st_size,m['target_sha'])
