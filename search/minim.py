# Run from this folder: python3 minim.py (several minutes; output kept in minim.out)
# greedy minimisation: try deleting helper points from the 26-point instance while the solver still reports no NE
import subprocess,sys
D=[list(map(int,l.split())) for l in open('../instance_26.txt')]
keep=list(range(26))
order=[16+2*i+1 for i in range(5)]+[6+2*i+1 for i in range(5)]+[16+2*i for i in range(5)]+[6+2*i for i in range(5)]
for x in order:
    trial=[p for p in keep if p!=x]
    open('Dtrial.txt','w').write('\n'.join(' '.join(str(D[a][b]) for b in trial) for a in trial)+'\n')
    r=subprocess.run(['python3','../verify_no_ne.py','Dtrial.txt'],capture_output=True,text=True).stdout.split('\n')[0]
    print('remove',x,'->',r,flush=True)
    if r.startswith('NO PURE'): keep=trial
print('kept',keep,len(keep),flush=True)
open('Dmin.txt','w').write('\n'.join(' '.join(str(D[a][b]) for b in keep) for a in keep)+'\n')
