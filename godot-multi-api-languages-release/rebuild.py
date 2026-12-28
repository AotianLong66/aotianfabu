"""Rebuild a complete Godot 4.6.3 pack by replacing only the compiled main script."""
from pathlib import Path
import struct, hashlib, sys
EXPECTED_OLD="f806d59afd0d17d9464b38ac27a373035ac82f25ce6e097a123d45658f36e0b2"
KEY="scripts/feature_panels.gdc"

def parse(b):
    assert struct.unpack_from("<6I",b)==(0x43504447,3,4,6,3,2)
    base,d=struct.unpack_from("<QQ",b,24)
    n=struct.unpack_from("<I",b,d)[0]
    cur=d+4; entries={}
    for _ in range(n):
        length=struct.unpack_from("<I",b,cur)[0]; cur+=4
        name=b[cur:cur+length].rstrip(b"\x00").decode(); cur+=length
        off,size,md5,flag=struct.unpack_from("<QQ16sI",b,cur)
        assert flag==0 and base+off+size<=d
        assert name not in entries and hashlib.md5(b[base+off:base+off+size]).digest()==md5
        entries[name]=(off,size,md5,cur)
        cur+=36
    assert cur==len(b)
    return base,d,entries

def replace(old,newscript):
    assert hashlib.sha256(old).hexdigest()==EXPECTED_OLD
    base,d,entries=parse(old)
    off,size,_,pos=entries[KEY]
    previous_pad=(size+15)//16*16
    next_pad=(len(newscript)+15)//16*16
    delta=next_pad-previous_pad
    begin=base+off; end=begin+previous_pad
    assert old[begin+size:end]==b"\x00"*(previous_pad-size)
    result=bytearray(old[:begin]+newscript+b"\x00"*(next_pad-len(newscript))+old[end:])
    struct.pack_into("<Q",result,32,d+delta)
    for name,(o,s,h,p) in entries.items():
        if name==KEY:
            struct.pack_into("<QQ16s",result,p+delta,o,len(newscript),hashlib.md5(newscript).digest())
        elif o>off:
            struct.pack_into("<Q",result,p+delta,o+delta)
    _,_,newentries=parse(result)
    assert set(newentries)==set(entries)
    assert all(entries[k][1:3]==newentries[k][1:3] for k in entries if k!=KEY)
    print("Exact unchanged resources:", len(entries)-1, "of",len(entries))
    return result

if __name__=="__main__":
    old,script,out=map(Path,sys.argv[1:4])
    out.write_bytes(replace(old.read_bytes(),script.read_bytes()))
    print("SHA256",hashlib.sha256(out.read_bytes()).hexdigest())
