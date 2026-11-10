/* Illustrative mechanical channel geometry; no biological or clinical calibration. */
(function(root){'use strict';
const coverage=typeof module!=='undefined'&&module.exports?require('./coverage-model.js'):root.MNCoverage;
const EVENT_CAP=12000;
function rng(seed){let s=seed>>>0;return()=>{s=(1664525*s+1013904223)>>>0;return s/4294967296;};}
function scenario(s){
for(const k of ['shaft','ratio','density','side','slice'])if(!Number.isFinite(s[k]))throw Error('Invalid '+k);
if(s.shaft<0||s.shaft>600||s.ratio<0||s.ratio>150||s.density<0||s.density>2e7||s.side<1||s.side>10||s.slice<0||s.slice>5)throw Error('Check diameter, density, zoom and slice ranges.');
if(!['movement','density'].includes(s.mode))throw Error('Unknown density mode');
let x={mode:'passes',nano:s.nano,pins:s.pins,frequency:s.frequency,area:1,faceArea:1,speed:s.speed,width:s.width,passes:s.passes,seconds:1,duty:1,overlap:s.overlap,penetration:s.penetration,dispersion:1,diameter:s.shaft*s.ratio/100,depth:s.depth,low:s.low,high:s.high,sc:.02,epidermis:.1,papillary:.25,reticular:1.2};
if(s.mode==='density')Object.assign(x,{mode:'time',pins:1,frequency:s.density,seconds:1,penetration:1});
const r=coverage.model(x),area=s.side*s.side/100,reach=coverage.depthFraction(s.slice,r.lo,r.hi),activeDensity=r.density*reach;
return {input:s,geometry:r,diameter:x.diameter,area,expectedCount:r.density*area,activeDensity,sliceFootprint:-Math.expm1(-activeDensity*r.channelArea),gridPitch:r.density>0?10/Math.sqrt(r.density):null};
}
function samples(density,width,height,lo,hi,seed=719){if(![density,width,height,lo,hi].every(Number.isFinite)||density<0||width<=0||height<=0||lo<0||hi<lo)throw Error('Invalid spatial sample');const expected=density*width*height/100,count=Math.round(expected);if(count>EVENT_CAP)return {expected,count,limited:true,points:[]};const rand=rng(seed),points=[];for(let i=0;i<count;i++){const x=rand()*width,y=rand()*height,u=rand();points.push({x,y,depth:lo+(hi-lo)*u});}return {expected,count,limited:false,points};}
function rasterStats(points,diameter,side,z,res=180){
if(!Number.isFinite(diameter)||diameter<0||!Number.isFinite(side)||side<=0||!Number.isFinite(z)||!Number.isInteger(res)||res<10||res>600)throw Error('Invalid raster parameters');
const active=points.filter(p=>p.depth>=z),radius=diameter/2000/side*res;
if(active.length*Math.pow(2*radius+3,2)>8e6)return null;
const cells=new Uint16Array(res*res);if(radius>0)for(const p of active){const cx=p.x/side*res,cy=p.y/side*res;for(let y=Math.floor(cy-radius);y<=Math.ceil(cy+radius);y++)for(let x=Math.floor(cx-radius);x<=Math.ceil(cx+radius);x++){if((x+.5-cx)**2+(y+.5-cy)**2<=radius**2){const xx=(x%res+res)%res,yy=(y%res+res)%res;cells[yy*res+xx]++;}}}
let union=0,repeat=0;for(const n of cells){if(n)union++;if(n>=2)repeat++;}return {union:union/cells.length,repeat:repeat/cells.length,events:active.length,resolution:res};
}
const api={EVENT_CAP,rng,scenario,samples,rasterStats};if(typeof module!=='undefined'&&module.exports)module.exports=api;root.MNDiagram=api;
})(typeof window!=='undefined'?window:globalThis);
