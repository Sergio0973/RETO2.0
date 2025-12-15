def procesar_segmentos(s,d,i=0):
    if i==len(s):return
    a,b=s[i].split(':',1);a=a.strip();d.setdefault(a,0);procesar_adyacentes(b.split(),a,d);procesar_segmentos(s,d,i+1)
def procesar_adyacentes(ns,a,d,j=0):
    if j==len(ns):return
    n=ns[j].strip()
    if n:d.setdefault(n,0);d[a]+=1;d[n]+=1
    procesar_adyacentes(ns,a,d,j+1)
def calcular_grados_linea(l):d={};procesar_segmentos(l.split(';'),d);return ", ".join(f"{k}={d[k]}" for k in sorted(d))
t=int(input());print("\n".join(calcular_grados_linea(input().strip()) for _ in range(t)))
