// shared lib: find one NE of a hitting game given hit tables h[u][X] (X bitmask over n vertices), n<=10
#include <bits/stdc++.h>
using namespace std;
static int n,full; static vector<vector<unsigned char>> valid; static int st[10][10]; static int found; static int *outp;
static void dfs(int a,int b){ if(found)return;
 if(a==n-1){ int u=n-1,I=0,T=0; for(int w=0;w<u;w++){ if(st[w][u]==1)I|=1<<w; else if(st[w][u]==2)T|=1<<w; } if(valid[u][I*full+T]){found=1; int k=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)outp[k++]=st[i][j];} return; }
 for(int s=0;s<3&&!found;s++){ st[a][b]=s; if(b==n-1){ int u=a,I=0,T=0; for(int w=0;w<u;w++){ if(st[w][u]==1)I|=1<<w; else if(st[w][u]==2)T|=1<<w; } for(int w=u+1;w<n;w++){ if(st[u][w]==1)T|=1<<w; else if(st[u][w]==2)I|=1<<w; } if(!valid[u][I*full+T])continue; dfs(a+1,a+2);} else dfs(a,b+1);} }
extern "C" int find_ne(int n_, const unsigned char* h, int* out){ // h[u*full+X]=1 if X hits all sets of u. out: st for pairs i<j: 0 none,1 i owns,2 j owns
 n=n_; full=1<<n; valid.assign(n,vector<unsigned char>((size_t)full*full,0));
 for(int u=0;u<n;u++){ const unsigned char*hu=h+(size_t)u*full; int all=(full-1)&~(1<<u);
  for(int I=all;;I=(I-1)&all){ int rest=all&~I; int best=99; 
    // min |T| with h[I|T]
    for(int T=rest;;T=(T-1)&rest){ if(hu[I|T]){int p=__builtin_popcount(T); if(p<best)best=p;} if(!T)break; }
    if(best<99) for(int T=rest;;T=(T-1)&rest){ if(hu[I|T]&&__builtin_popcount(T)==best)valid[u][(size_t)I*full+T]=1; if(!T)break; }
    if(!I)break; } }
 found=0; outp=out; dfs(0,1); return found; }
