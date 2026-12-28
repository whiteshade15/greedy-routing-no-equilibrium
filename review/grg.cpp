// Reviewer's independent programs for the undirected greedy routing reachability game.
// Modes:
//   grg brute n K R seed kind   : R random metrics; NE by DEFINITION over all 2^(n(n-1)) profiles (n<=6),
//                                 compared profile-by-profile with the local characterisation and (count) with the DFS checker.
//                                 kind=0: distances = 50 + random rank (K=0: all distinct, K>0: values in 1..K => ties);
//                                 kind=1: squared distances of random integer points in the plane grid [0,K]^2 (ties likely).
//   grg dfs file [limit] [strong=1]: exhaustive DFS checker (uses Lemma 1(c)) on a distance-matrix file; counts NE (stops at limit).
//   grg verify file profile     : definition-level check of one profile (n<=20): every agent, all 2^(n-1) deviations, graph search.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned int u32; typedef long long ll; typedef unsigned long long u64;
int n; int D[32][32];
static inline int pc(u32 x){return __builtin_popcount(x);}
// ---------- definition: greedy reachability by explicit graph search
bool greedy_reach(const u32* adj,int u,int v){ // DFS from u, only steps x->y with D[y][v]<D[x][v]
  u32 seen=1u<<u; int st[32],sp=0; st[sp++]=u;
  while(sp){ int x=st[--sp]; if(x==v)return true;
    for(u32 m=adj[x];m;m&=m-1){int y=__builtin_ctz(m); if(D[y][v]<D[x][v] && !(seen>>y&1)){seen|=1u<<y;st[sp++]=y;}} }
  return false; }
bool greedy_connected(const u32* adj,int u){ for(int v=0;v<n;v++) if(v!=u && !greedy_reach(adj,u,v)) return false; return true; }
// ---------- local sets C(u,v)
vector<u32> fam[32];
void build_fam(){ for(int u=0;u<n;u++){ fam[u].clear(); for(int v=0;v<n;v++) if(v!=u){ u32 m=0; for(int y=0;y<n;y++) if(y!=u && D[y][v]<D[u][v]) m|=1u<<y; fam[u].push_back(m);} sort(fam[u].begin(),fam[u].end()); fam[u].erase(unique(fam[u].begin(),fam[u].end()),fam[u].end()); } }
int mh_best;
void mh(const u32* sets,int k,u32 chosen,int cnt){ if(cnt>=mh_best)return; int bi=-1,bp=99;
  for(int i=0;i<k;i++) if(!(sets[i]&chosen)){int p=pc(sets[i]); if(p<bp){bp=p;bi=i;}}
  if(bi<0){mh_best=cnt;return;}
  for(u32 m=sets[bi];m;m&=m-1) mh(sets,k,chosen|(m&-m),cnt+1); }
// is S a minimum-size set among those S' with I ∪ S' hitting all of fam[u] ?
bool local_ok(int u,u32 S,u32 I){ u32 F[32]; int k=0; for(u32 P:fam[u]){ if(!(P&(S|I)))return false; if(!(P&I))F[k++]=P; }
  mh_best=pc(S); mh(F,k,0,0); return mh_best==pc(S); }
// ---------- DFS checker (pairs in increasing distance order; state 0 none,1 a buys b,2 b buys a,3 both)
bool strongPrune=true; vector<pair<int,int>> ord; u32 S_[32],I_[32],Und[32]; ll ne_cnt, ne_lim, nodes; vector<u32> firstNE;
bool canBuy(int w,int u){ // could w (pair w-u undecided) still buy u in an equilibrium?  u needs a private set at w
  for(u32 P:fam[w]) if((P>>u&1) && !(P&I_[w]) && !(P&S_[w])) return true; return false; }
bool okAgent(int u){ u32 N=S_[u]|I_[u]|Und[u];
  for(u32 P:fam[u]) if(!(P&N)) return false;                     // coverage still possible
  for(u32 m=S_[u];m;m&=m-1){ u32 yb=m&-m; bool priv=false;       // each bought edge needs a private set (necessary for minimality)
    for(u32 P:fam[u]) if(!(P&I_[u]) && (P&S_[u])==yb){priv=true;break;} if(!priv)return false; }
  if(!Und[u]) return local_ok(u,S_[u],I_[u]);                    // exact test once u is fully decided
  if(strongPrune){ // final |S_u| = opt(I_final) <= opt(I_dec);  final S_u contains S_dec and meets every set that no possible buyer can meet
    u32 Ipot=I_[u]; for(u32 m=Und[u];m;m&=m-1){int w=__builtin_ctz(m); if(canBuy(w,u))Ipot|=1u<<w;}
    u32 F[32]; int k=0; for(u32 P:fam[u]) if(!(P&I_[u]))F[k++]=P; mh_best=99; mh(F,k,0,0); int UB=mh_best;
    k=0; for(u32 P:fam[u]) if(!(P&Ipot)&&!(P&S_[u]))F[k++]=P; mh_best=UB-pc(S_[u])+1; if(mh_best<0)return false; mh(F,k,0,0); if(pc(S_[u])+mh_best>UB) return false; }
  return true; }
void dfs(int k){ nodes++; if(ne_cnt>=ne_lim)return;
  if(k==(int)ord.size()){ if(!ne_cnt) firstNE.assign(S_,S_+n); ne_cnt++; return; }
  int a=ord[k].first,b=ord[k].second; Und[a]&=~(1u<<b); Und[b]&=~(1u<<a);
  for(int s=0;s<4;s++){ if(s&1)S_[a]|=1u<<b,I_[b]|=1u<<a; if(s&2)S_[b]|=1u<<a,I_[a]|=1u<<b;
    if(okAgent(a)&&okAgent(b)) dfs(k+1);
    S_[a]&=~(1u<<b); I_[b]&=~(1u<<a); S_[b]&=~(1u<<a); I_[a]&=~(1u<<b); }
  Und[a]|=1u<<b; Und[b]|=1u<<a; }
ll run_dfs(ll lim){ build_fam(); ord.clear(); for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)ord.push_back({a,b});
  auto mand=[](const pair<int,int>&p){ u32 a=1u<<p.first,b=1u<<p.second; for(u32 P:fam[p.first])if(P==b)return 0; for(u32 P:fam[p.second])if(P==a)return 0; return 1; };
  // order: mandatory edges first (a singleton C-set), then increasing distance
  stable_sort(ord.begin(),ord.end(),[&](auto&x,auto&y){ int mx=mand(x),my=mand(y); if(mx!=my)return mx<my; return D[x.first][x.second]<D[y.first][y.second];});
  for(int u=0;u<n;u++){S_[u]=I_[u]=0;Und[u]=((n==32?0xffffffffu:((1u<<n)-1)))&~(1u<<u);} ne_cnt=0;ne_lim=lim;nodes=0; dfs(0); return ne_cnt; }
// ---------- brute force by definition (n<=6)
int eidx[8][8]; vector<unsigned char> connTab; u32 emask[8][64]; u32 T[8];
ll cntDef,cntLoc,cntMis; vector<unsigned char> locTab[8]; vector<int> devOrder; 
void leaf(){ u32 G=0; for(int u=0;u<n;u++)G|=emask[u][T[u]];
  bool neDef=true;
  for(int u=0;u<n&&neDef;u++){ u32 O=0; for(int w=0;w<n;w++)if(w!=u)O|=emask[w][T[w]];
    int cu = (connTab[G]>>u&1)? pc(T[u]) : 1000;
    // try quick candidates first (pure speed-up; any strictly cheaper deviation refutes NE), then all 2^(n-1) strategies
    if(cu==1000){ u32 all=((1u<<n)-1)&~(1u<<u); if(connTab[O|emask[u][all]]>>u&1){neDef=false;break;} }
    for(u32 m=T[u];m&&neDef;m&=m-1){ u32 S2=T[u]&~(m&-m); if(connTab[O|emask[u][S2]]>>u&1){ if(pc(S2)<cu) neDef=false; } }
    if(!neDef)break;
    for(u32 S2=0;S2<(1u<<n);S2++){ if(S2>>u&1)continue; int c2=(connTab[O|emask[u][S2]]>>u&1)?pc(S2):1000; if(c2<cu){neDef=false;break;} } }
  bool neLoc=true;
  for(int u=0;u<n&&neLoc;u++){ u32 I=0; for(int w=0;w<n;w++)if(w!=u&&(T[w]>>u&1))I|=1u<<w; if(!locTab[u][(I<<n)|T[u]])neLoc=false; }
  cntDef+=neDef; cntLoc+=neLoc; cntMis+=(neDef!=neLoc); }
void rec(int u){ if(u==n){leaf();return;} for(u32 S=0;S<(1u<<n);S++){ if(S>>u&1)continue; T[u]=S; rec(u+1);} }
void brute_one(){ int m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)eidx[i][j]=eidx[j][i]=m++;
  for(int u=0;u<n;u++)for(u32 S=0;S<(1u<<n);S++){u32 e=0; for(int w=0;w<n;w++)if(w!=u&&(S>>w&1))e|=1u<<eidx[u][w]; emask[u][S]=e;}
  connTab.assign(1u<<m,0);
  for(u32 G=0;G<(1u<<m);G++){ u32 adj[32]={0}; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(G>>eidx[i][j]&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}
    unsigned char c=0; for(int u=0;u<n;u++)if(greedy_connected(adj,u))c|=1<<u; connTab[G]=c; }
  build_fam(); for(int u=0;u<n;u++){ locTab[u].assign(1u<<(2*n),0); for(u32 I=0;I<(1u<<n);I++){ if(I>>u&1)continue; for(u32 S=0;S<(1u<<n);S++){ if(S>>u&1)continue; locTab[u][(I<<n)|S]=local_ok(u,S,I);} } }
  cntDef=cntLoc=cntMis=0; rec(0); }
bool is_metric(){ for(int i=0;i<n;i++){ if(D[i][i])return false; for(int j=0;j<n;j++){ if(i!=j&&D[i][j]<=0)return false; if(D[i][j]!=D[j][i])return false; for(int k=0;k<n;k++) if(D[i][j]>D[i][k]+D[k][j])return false; } } return true; }
void readfile(const char* f){ ifstream in(f); string line; n=0; while(getline(in,line)){ istringstream ss(line); int x,j=0; while(ss>>x)D[n][j++]=x; if(j)n++; } }
int main(int argc,char**argv){ string mode=argv[1];
  if(mode=="brute"){ n=atoi(argv[2]); int K=atoi(argv[3]),R=atoi(argv[4]),seed=atoi(argv[5]),kind=atoi(argv[6]); mt19937 rng(seed);
    FILE* dump= argc>7? fopen(argv[7],"a"):nullptr;
    ll totMis=0,dfsMis=0,noNE=0,notMetric=0,ties=0; ll minNE=LLONG_MAX,maxNE=0;
    for(int t=0;t<R;t++){ int m=n*(n-1)/2; vector<int> rk(m); iota(rk.begin(),rk.end(),1);
      if(kind==0){ if(K==0)shuffle(rk.begin(),rk.end(),rng); else for(auto&x:rk)x=1+rng()%K; int e=0; for(int i=0;i<n;i++){D[i][i]=0;for(int j=i+1;j<n;j++){D[i][j]=D[j][i]=50+rk[e++];}} if(!is_metric())notMetric++; }
      else { int X[8],Y[8]; bool distinct; do{ distinct=true; for(int i=0;i<n;i++){X[i]=rng()%(K+1);Y[i]=rng()%(K+1);} for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(X[i]==X[j]&&Y[i]==Y[j])distinct=false; }while(!distinct);
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)D[i][j]=(X[i]-X[j])*(X[i]-X[j])+(Y[i]-Y[j])*(Y[i]-Y[j]); /* squared Euclidean: same order as Euclidean */ }
      set<int> vals; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)vals.insert(D[i][j]); if((int)vals.size()<m)ties++;
      brute_one(); ll c3=run_dfs(LLONG_MAX);
      totMis+=cntMis; if(c3!=cntDef)dfsMis++; if(cntDef==0)noNE++; minNE=min(minNE,cntDef); maxNE=max(maxNE,cntDef);
      if(dump){ fprintf(dump,"%d %lld",n,cntDef); for(int i=0;i<n;i++)for(int j=0;j<n;j++)fprintf(dump," %d",D[i][j]); fprintf(dump,"\n"); } }
    printf("brute n=%d K=%d kind=%d seed=%d metrics=%d with_ties=%lld not_metric=%lld | profiles/metric=2^%d | per-profile mismatches(definition vs local lemma)=%lld | metrics where DFS count != definition count=%lld | metrics without NE=%lld | NE count range [%lld,%lld]\n",n,K,kind,seed,R,ties,notMetric,n*(n-1),totMis,dfsMis,noNE,minNE,maxNE);
  } else if(mode=="dfs"){ readfile(argv[2]); ll lim= argc>3? atoll(argv[3]):LLONG_MAX; if(argc>4) strongPrune=atoi(argv[4]); if(!is_metric()){printf("NOT A METRIC\n");return 1;}
    ll c=run_dfs(lim); printf("dfs n=%d metric=yes search_nodes=%lld NE_found=%lld%s\n",n,nodes,c,(c>=lim?" (stopped at limit)":" (search space exhausted)"));
    if(c){ printf("first NE:"); for(int u=0;u<n;u++){printf(" %d:[",u); bool f=true; for(int w=0;w<n;w++)if(firstNE[u]>>w&1){printf(f?"%d":",%d",w);f=false;} printf("]");} printf("\n");
      if(n<=20){ // definition-level verification of the first NE
        u32 adj[32]={0}; for(int u=0;u<n;u++)for(int w=0;w<n;w++)if(firstNE[u]>>w&1){adj[u]|=1u<<w;adj[w]|=1u<<u;}
        bool ok=true; for(int u=0;u<n&&ok;u++){ if(!greedy_connected(adj,u)){ok=false;break;} int cu=pc(firstNE[u]);
          u32 base[32]; for(int x=0;x<n;x++)base[x]=0; for(int a=0;a<n;a++)if(a!=u)for(int w=0;w<n;w++)if(firstNE[a]>>w&1){base[a]|=1u<<w;base[w]|=1u<<a;}
          for(u32 S2=0;S2<(1u<<n)&&ok;S2++){ if((S2>>u&1)||pc(S2)>=cu)continue; u32 ad[32]; memcpy(ad,base,sizeof(ad)); for(int w=0;w<n;w++)if(S2>>w&1){ad[u]|=1u<<w;ad[w]|=1u<<u;} if(greedy_connected(ad,u))ok=false; } }
        printf("definition-level verification of first NE (all cheaper deviations of every agent, graph search): %s\n",ok?"IS A NASH EQUILIBRIUM":"FAILED"); } }
  }
  return 0; }
