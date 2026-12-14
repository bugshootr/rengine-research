function benchmark(){
 const N=5805, selected=Math.round(N*24/56), pool=N-selected, vt=98, alpha=.05,target=.95;
 const lf=[0];for(let i=1;i<=N;i++)lf.push(lf[i-1]+Math.log(i));
 const lc=(n,k)=>k<0||k>n?-Infinity:lf[n]-lf[k]-lf[n-k];
 function pmf(M,K,n,k){return Math.exp(lc(K,k)+lc(M-K,n-k)-lc(M,n));}
 function cdf(M,K,n,k){let q=0;for(let i=Math.max(0,n-(M-K));i<=Math.min(k,K,n);i++)q+=pmf(M,K,n,i);return Math.min(1,q)}
 function critical(M,R,n){let last=-1,seenFail=false;for(let k=0;k<=n;k++){const Kn=Math.floor((R+k)/target-R)+1;const pass=Kn>M||cdf(M,Kn,n,k)<alpha;if(pass){if(seenFail)throw Error("Nonprefix rejection region");last=k;}else seenFail=true;}return last}
 const rows=[];
 for(const R of [500,1000,1500]){
  for(const n of [100,200,400,600,800,1000]){
   const crit=critical(pool,R,n);
   for(const K of [0,10,25,50,100,200]){
    const power=crit<0?0:cdf(pool,K,n,crit);
    let unsafe=0;for(let k=Math.max(0,n-(pool-K));k<=Math.min(crit,K,n);k++)if((R+k)/(R+K)<target)unsafe+=pmf(pool,K,n,k);
    for(const ve of [36.43,43.28]){
     const savingIfCert=(pool-n)/N-ve/vt;
     const expectedSaving=power*(pool-n)/N-ve/vt;
     const requiredPower=ve/vt*N/(pool-n);
     rows.push({R,K,n,ve,crit,power,unsafe,savingIfCert,expectedSaving,requiredPower});
    }
   }
  }
 }
 return {N,selected,pool,rows,breakEven:[36.43,43.28].map(ve=>({ve,maxAudit:Math.floor(pool-N*ve/vt)}))}
}
const result=benchmark(); const cols=Object.keys(result.rows[0]); console.log(cols.join(',')); for(const r of result.rows) console.log(cols.map(c=>Number(r[c].toFixed(8))).join(','));
