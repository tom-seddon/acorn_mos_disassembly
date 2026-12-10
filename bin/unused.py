#!/usr/bin/python3
import sys,os,os.path,argparse,re

##########################################################################
##########################################################################

def fatal(msg):
    sys.stderr.write(f'''FATAL: {msg}\n''')
    sys.exit(1)

##########################################################################
##########################################################################

def main2(options):
    unused_re=re.compile(br'''^[0-9]+\s+=(?P<value>[0-9]+)\s+(?P<name>[a-zA-Z_][a-zA-Z0-9_]*)UnusedSize=''',re.MULTILINE)
    
    with open(options.input_path,'rb') as f: data=f.read()

    unuseds={}
    for m in re.finditer(unused_re,data):
        value=int(m.group('value'))
        name=m.group('name')
        unuseds[name.decode('ascii')]=value

    line=''
    total=0

    def add(key,optional=False):
        nonlocal total,line
        value=unuseds.get(key,None)
        if value is None:
            if not optional:
                fatal(f'''{options.input_path}: value not found for: {key}''')
        else:
            del unuseds[key]
            total+=value
            if len(line)>0: line+='; '
            line+='%s: %d'%(key,value)

    add('utils')
    add('mos')
    add('io',optional=True)

    print('%s: %d (%s)'%(
        os.path.splitext(os.path.basename(options.input_path))[0],
        total,
        line))

    if options.full:
        for key in sorted(unuseds.keys()):
            print('    %s: %d'%(key,unuseds[key]))

##########################################################################
##########################################################################

def main(argv):
    parser=argparse.ArgumentParser()

    parser.add_argument('input_path',metavar='FILE',help='''read listing file from %(metavar)s''')
    parser.add_argument('--full',action='store_true',help='''print full list of all UnusedSize values''')

    main2(parser.parse_args(argv))

##########################################################################
##########################################################################

if __name__=='__main__': main(sys.argv[1:])
