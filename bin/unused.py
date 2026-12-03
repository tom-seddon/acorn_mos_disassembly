#!/usr/bin/python3
import sys,os,os.path

def main(argv):
    with open(argv[0],'rb') as f: data=f.read()

    def find(s,optional=False):
        i=data.find(s)
        if optional and i<0: return None
        assert i>=0,s

        while i>0 and data[i]!=ord('='): i-=1
        assert i>0
        i+=1

        j=i
        while chr(data[j]).isdigit(): j+=1

        return int(data[i:j])

    mosn=find(b'mosUnusedSize')
    utilsn=find(b'utilsUnusedSize')
    ion=find(b'ioUnusedSize',optional=True)

    line='%s: %d (utils: %d; MOS: %d'%(os.path.splitext(os.path.basename(argv[0]))[0],
                                       utilsn+mosn+(ion or 0),
                                       utilsn,
                                       mosn)

    if ion is not None: line+='; I/O: %d'%ion

    line+=')'
                                       
    print(line)

if __name__=='__main__': main(sys.argv[1:])
