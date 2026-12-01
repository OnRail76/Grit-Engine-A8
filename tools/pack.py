#!/usr/bin/env python3
"""Empaquetador XEX genérico con validación de segmentos y RUNAD."""
import argparse, struct, pathlib

def xex(segments, entry):
    if not 0 <= entry <= 65535: raise ValueError('RUNAD fuera de rango')
    out=bytearray(b'\xff\xff'); used=[]
    for addr,data in segments:
        end=addr+len(data)-1
        if not data or not 0<=addr<=end<=65535: raise ValueError('segmento inválido')
        if addr<=0x2e1 and end>=0x2e0: raise ValueError('segmento pisa RUNAD')
        if any(addr<=b and end>=a for a,b in used): raise ValueError('segmentos solapados')
        used.append((addr,end)); out.extend(struct.pack('<HH',addr,end));out.extend(data)
    if not any(a<=entry<=b for a,b in used): raise ValueError('entrada fuera de segmentos')
    out.extend(struct.pack('<HHH',0x2e0,0x2e1,entry)); return bytes(out)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('-o',required=True);p.add_argument('--entry',required=True,type=lambda s:int(s,0));p.add_argument('segment',nargs='+',help='0x2000:ruta.bin');a=p.parse_args()
    try:
        seg=[(int(s.split(':',1)[0],0),pathlib.Path(s.split(':',1)[1]).read_bytes()) for s in a.segment]; data=xex(seg,a.entry);pathlib.Path(a.o).write_bytes(data)
    except (ValueError,OSError) as e:p.error(str(e))
if __name__=='__main__':main()
