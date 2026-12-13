from glob import*;a=[*open(f:=glob('/input/*')[0])][1:];w=open('/output/%sout'%f[7:-2],'w').write
while a:
 R,C=map(int,a.pop(0).split());g=''.join(a[:R])+'#'*-~C;a=a[R:];v=q={g.find('S')};e={g.find('E')};d=0
 while q and e-q:q={x+y for x in q for y in(1,-1,-~C,~C)if g[x+y]>'#'}-v;v|=q;d+=1
 w(f'{(e<=q)*d or-1}\n')
