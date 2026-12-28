"""Restore candidate from exact public v24 and seven Godot 4.6.3 Android compiled scripts."""
from pathlib import Path
import struct, hashlib, gzip, sys
from rebuild import parse
BASE="1d09bfe872cb6a58bcedc67ba4576134ec2dc13f794c8fa234dccd4705fb5430"
NAMES=["scripts/main.gdc","scripts/feature_panels.gdc","scripts/ui_text.gdc","scripts/chat_feed.gdc","scripts/world.gdc","scripts/jianghu_map.gdc","scripts/buff_status.gdc"]
def sha(b):return hashlib.sha256(b).hexdigest()
def patch(before,repls):
 assert sha(before)==BASE
 base,d,old=parse(before)
 assert set(repls)==set(NAMES)
 current=before
 for key,repl in repls.items():
  base,d,entries=parse(current)
  off,size,_,pos=entries[key]
  old_pad=(size+15)//16*16
  new_pad=(len(repl)+15)//16*16
  delta=new_pad-old_pad
  begin=base+off;end=begin+old_pad
  assert current[begin+size:end]==b"\0"*(old_pad-size)
  result=bytearray(current[:begin]+repl+b"\0"*(new_pad-len(repl))+current[end:])
  struct.pack_into("<Q",result,32,d+delta)
  for name,(o,s,h,p) in entries.items():
   if name==key:struct.pack_into("<QQ16s",result,p+delta,o,len(repl),hashlib.md5(repl).digest())
   elif o>off:struct.pack_into("<Q",result,p+delta,o+delta)
  current=bytes(result)
 _,_,new=parse(current)
 assert set(old)==set(new)
 assert all(old[k][1:3]==new[k][1:3] for k in old if k not in repls)
 print("Unchanged resources:",len(old)-len(repls),"/",len(old))
 return current
if __name__=="__main__":
 before=Path(sys.argv[1]).read_bytes()
 pack=Path(sys.argv[2])
 if pack.is_file():
  b=pack.read_bytes();base,_,entries=parse(b)
  repls={key:b[base+entries[key][0]:base+entries[key][0]+entries[key][1]] for key in NAMES}
  for key,v in repls.items():(Path(__file__).parent/(Path(key).name+".gz")).write_bytes(gzip.compress(v,mtime=0))
 else:
  repls={key:gzip.decompress((pack/(Path(key).name+".gz")).read_bytes()) for key in NAMES}
 result=patch(before,repls)
 Path(sys.argv[3]).write_bytes(result)
 print("Candidate bytes",len(result),"SHA256",sha(result))
