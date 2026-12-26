// Exhaustive prefix index for seven matched marks. Input lists are sorted.
#include <algorithm>
#include <vector>
#include <cstdio>
using namespace std;

struct Prefix { int j,k,l,next; };
constexpr int stride=612;
int bin(double v) { return int(v*100); }
bool extend(double u,double v,double &lo,double &hi) {
    lo=max(lo,(v-u-.002)/u);
    hi=min(hi,(v-u+.002)/u);
    return lo<=hi;
}
bool finish(const double *u, int p, const double *y, const double *end,
            double start, double lo, double hi) {
    if(p==6) return true;
    // Scan through all possible marks, retaining ties at either boundary.
    for(;y<end;++y) {
        double v=*y-start;
        if((v-u[p]-.002)/u[p]>hi) break;
        double a=lo,b=hi;
        if(extend(u[p],v,a,b) && finish(u,p+1,y+1,end,start,a,b)) return true;
    }
    return false;
}
int main() {
    int m,n;
    if(scanf("%d%d",&m,&n)!=2) return 1;
    vector<double> y(n);
    for(double &v:y) if(scanf("%lf",&v)!=1) return 1;
    vector<int> heads(stride*stride,-1);
    vector<Prefix> index;
    // At most one of the first three gaps can be omitted. Hence
    // elapsed bounds 4 and 6 s before allowing slope and jitter.
    for(int j=0;j<n;j++)
        for(int k=j+1;k<n && y[k]-y[j]<4.01;k++)
            for(int l=k+1;l<n && y[l]-y[j]<6.01;l++) {
                int key=bin(y[k]-y[j])*stride+bin(y[l]-y[j]);
                index.push_back({j,k,l,heads[key]});
                heads[key]=int(index.size())-1;
            }
    for(int r=0;r<m;r++) {
        int i;
        double elapsed[7];
        if(scanf("%d",&i)!=1) return 1;
        for(double &v:elapsed) if(scanf("%lf",&v)!=1) return 1;
        for(int skip=0;skip<6;skip++) {
            double u[6];
            for(int h=0;h<6;h++) u[h]=elapsed[h+(h>=skip)];
            // Both prefix tolerances are below one 10 ms bin.
            for(int a=bin(u[0])-1;a<=bin(u[0])+1;a++)
                for(int b=bin(u[1])-1;b<=bin(u[1])+1;b++)
                    for(int t=heads[a*stride+b];t!=-1;t=index[t].next) {
                        auto [j,k,l,next]=index[t];
                        double lo=-.001,hi=.001;
                        if(extend(u[0],y[k]-y[j],lo,hi) &&
                           extend(u[1],y[l]-y[j],lo,hi) &&
                           finish(u,2,y.data()+l+1,y.data()+n,y[j],lo,hi))
                            printf("%d %d\n",i,j);
                    }
        }
    }
}
