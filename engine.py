import math, random, statistics, hashlib, json, sqlite3, tempfile, pathlib, collections, time, heapq, re, itertools, hmac
from statistics import mean, median

def result(metrics, chart, points, columns, rows, note):
    return dict(metrics=metrics, chart=chart, points=points, columns=columns, rows=rows, note=note)
def pct(x): return f'{100*x:.1f}%'
def f(x): return f'{x:.3f}'
def mae(a,b): return mean(abs(x-y) for x,y in zip(a,b))
def accuracy(a,b): return mean(x==y for x,y in zip(a,b))
def sigmoid(x): return 1/(1+math.exp(-max(-30,min(30,x))))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def percentile(a,q): return sorted(a)[min(len(a)-1,max(0,math.ceil(q*len(a))-1))]

def run(s):
    r=random.Random(152);data=[max(1,round(r.gauss(55+s*8,9))) for _ in range(24)];prior_a,prior_b=3.,.08;rows=[];points=[]
    for i,v in enumerate(data,1):
        a=prior_a+sum(data[:i]);b=prior_b+i;est=a/b;sd=math.sqrt(a)/b;rows.append((i,v,round(est,2),round(max(0,est-1.96*sd),2),round(est+1.96*sd,2)));points.append((f'D{i}',v,est))
    assert all(row[3]<=row[2]<=row[4] for row in rows)
    return result([('Observed days','24','Synthetic counts'),('Posterior rate',f'{rows[-1][2]:.1f}/day','Gamma–Poisson update'),('Approx. 95% interval',f'{rows[-1][3]}–{rows[-1][4]}','Normal approximation'),('Prior mean',f'{prior_a/prior_b:.1f}','Gamma shape/rate')],('Daily demand and posterior mean','Observed','Posterior'),points,['Day','Demand','Rate mean','Lower','Upper'],rows,'Conjugate Gamma–Poisson inference; interval approximates uncertainty in the rate, not predictive demand. No PyMC or ArviZ.')
