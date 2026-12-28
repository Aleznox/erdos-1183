import itertools, sys
from ortools.sat.python import cp_model
from multiprocessing import Pool

def has_family(n,T,K,timelimit=15):
    sets=[s for s in range(1<<n) if bin(s).count('1') in T]
    idx={s:i for i,s in enumerate(sets)}
    m=cp_model.CpModel(); x=[m.NewBoolVar(f"x{i}") for i in range(len(sets))]
    for i,a in enumerate(sets):
        for b in sets[i+1:]:
            u=a|b
            if u==a or u==b: continue
            if u in idx: m.AddBoolOr([x[i].Not(),x[idx[b]].Not(),x[idx[u]]])
            else: m.AddBoolOr([x[i].Not(),x[idx[b]].Not()])
    m.Add(sum(x)>=K)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=timelimit; s.parameters.num_search_workers=1
    st=s.Solve(m)
    return s.StatusName(st)

def evalword(word):
    # word length10, color0 contains size0
    out=[]
    for c in "01":
        T={i for i,ch in enumerate(word) if ch==c}
        out.append(has_family(9,T,11))
        if out[-1]=='OPTIMAL': # feasible family >=11 in this color, word fails for <=10
            return word,out
    return word,out

if __name__=="__main__":
    words=[]
    for bits in itertools.product("01",repeat=9):
        w='0'+''.join(bits)
        if 3<=w.count('1')<=6: words.append(w)
    print(len(words),"words",flush=True)
    done=0
    with Pool(4) as p:
        for word,out in p.imap_unordered(evalword,words,chunksize=2):
            done+=1
            if all(o=='INFEASIBLE' for o in out):
                print("FOUND <=10",word,out,flush=True)
            elif 'UNKNOWN' in out:
                print("UNKNOWN",word,out,flush=True)
            if done%50==0: print(done,flush=True)
    print("done",done)
