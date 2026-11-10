/* Geometric training model. No clinical calibration or safety/efficacy threshold. */
(function(root){'use strict';
const presets={m8s:{pins:18,frequency:null,label:'M8S: six gears; loaded Hz unknown'},m8:{pins:16,frequency:null,label:'M8: six gears; loaded Hz unknown'},a6s:{pins:16,frequency:null,label:'A6S: six gears; loaded Hz unknown'},a20:{pins:14,frequency:117,label:'A20 K230420 single-speed reference, 105–128 Hz; retail revision unresolved'},exceed:{pins:6,frequency:125,label:'Exceed K180778 reference, 100–150 Hz'},custom:{pins:18,frequency:null,label:'Manual scenario'}};
function depthFraction(z,lo,hi){if(hi===lo)return z<=lo?1:0;if(z<=lo)return 1;if(z>=hi)return 0;return (hi-z)/(hi-lo);}
function model(x){
for(const k of ['area','faceArea','speed','width','frequency','pins','passes','seconds','duty','overlap','penetration','dispersion','diameter','depth','low','high','sc','epidermis','papillary','reticular'])if(!Number.isFinite(x[k]))throw Error('Invalid '+k);
if(x.area<=0||x.faceArea<x.area||x.speed<=0||x.width<=0||x.frequency<0||x.pins<0||x.passes<0||x.seconds<0||x.duty<=0||x.duty>1||x.overlap<0||x.overlap>=1||x.penetration<0||x.penetration>1||x.dispersion<=0||x.dispersion>1||x.diameter<0||x.depth<0||x.low<0||x.high<x.low||x.sc<=0||x.epidermis<=x.sc||x.papillary<=0||x.reticular<=0)throw Error('Check input ranges: area ≤ reference face, overlap < 100%, SC < total epidermis, low ≤ high.');
if(!['passes','time'].includes(x.mode))throw Error('Unknown control mode');
const sweepRate=x.speed*x.width/10*(1-x.overlap),contact=x.mode==='passes'?x.passes*x.area/sweepRate:x.seconds*x.duty;
const elapsed=contact/x.duty,passes=contact*sweepRate/x.area;
const attempts=(x.nano?0:x.pins)*x.frequency*contact;
const realized=(x.depth===0?0:x.penetration)*attempts,density=realized/x.area;
const channelArea=Math.PI*Math.pow(x.diameter/20000,2),lambda=density*channelArea*x.dispersion;
const footprint=-Math.expm1(-lambda),repeat=Math.max(0,footprint-lambda*Math.exp(-lambda));
const lo=x.depth*x.low,hi=x.depth*x.high;
const atDepth=z=>-Math.expm1(-lambda*depthFraction(z,lo,hi));
const boundaries=[0,x.sc,x.epidermis,x.epidermis+x.papillary,x.epidermis+x.papillary+x.reticular];
const names=['Stratum corneum','Viable epidermis','Papillary dermis','Reticular dermis'];
const integrate=(a,b,steps=400)=>{let sum=0;for(let i=0;i<steps;i++)sum+=atDepth(a+(i+.5)*(b-a)/steps);return sum*(b-a)/steps;};
const layers=names.map((name,i)=>({name,top:boundaries[i],bottom:boundaries[i+1],fraction:integrate(boundaries[i],boundaries[i+1])/(boundaries[i+1]-boundaries[i])}));
return {contact,elapsed,passes,sweepRate,attempts,realized,density,channelArea,lambda,footprint,repeat,faceFootprint:x.area/x.faceArea*footprint,sweptFace:x.area/x.faceArea,trackPitch:x.frequency>0?x.speed*10/x.frequency:null,lo,hi,layers,atDepth,integrate};}
const api={presets,model,depthFraction};if(typeof module!=='undefined'&&module.exports)module.exports=api;root.MNCoverage=api;
})(typeof window!=='undefined'?window:globalThis);
