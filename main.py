from bisect import *
from os import chdir,environ,listdir
e=environ.get;g=next;chdir(e('MAKEFUN_INPUT_DIR','/input'));f=listdir()[0];a=map(int,open(f).read().split());o=''
for _ in range(g(a)):
 t=[]
 for x in[g(a)for _ in range(g(a))]:j=bisect_left(t,x);t[j:j+1]=x,
 o+=str(len(t))+'\n'
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
