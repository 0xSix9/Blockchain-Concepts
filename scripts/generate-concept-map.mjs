#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
const root=process.cwd(), output=path.join(root,'assets','concept-map.svg');
const skipped=new Set(['.git','.github','node_modules','assets','images','img','scripts','docs','dist']);
const sort=(a,b)=>a.localeCompare(b,undefined,{numeric:true,sensitivity:'base'});
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&apos;");
const short=(s,n)=>String(s).length>n?String(s).slice(0,n-1).trimEnd()+'…':String(s);
function title(dir){
 const file=path.join(dir,'README.md');
 const h1=fs.existsSync(file)?fs.readFileSync(file,'utf8').replace(/^\uFEFF/,'').match(/^#\s+(.+?)\s*#*\s*$/m)?.[1]:'';
 return (h1||path.basename(dir).replace(/^\d+[-_. ]*/,'').replace(/[-_]+/g,' '))
  .replaceAll(String.fromCharCode(96),'').replace(/[*_~]/g,'').replace(/\s+/g,' ').trim()
  .replace(/\bEvm\b/gi,'EVM').replace(/\bEip(?=\s?-?\d)/gi,'EIP')
  .replace(/\bDlt\b/gi,'DLT').replace(/\bPow\b/gi,'PoW').replace(/\bPos\b/gi,'PoS')
  .replace(/\bZk\b/gi,'ZK').replace(/\bIpfs\b/gi,'IPFS');
}
function directories(dir){return fs.readdirSync(dir,{withFileTypes:true}).filter(x=>x.isDirectory()&&!x.name.startsWith('.')&&!skipped.has(x.name.toLowerCase())).map(x=>x.name).sort(sort);}
function scan(dir){
 const result=[];
 for(const name of directories(dir)){
  const child=path.join(dir,name), nested=scan(child);
  if(fs.existsSync(path.join(child,'README.md'))) result.push({title:title(child),children:nested});
  else result.push(...nested);
 }
 return result;
}
function flatten(nodes,depth=0,result=[]){for(const node of nodes){result.push({title:node.title,depth});flatten(node.children,depth+1,result);}return result;}
function txt(x,y,value,cls,anchor='start'){return '<text class="'+cls+'" x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+esc(value)+'</text>';}
function card(section,x,y,width){
 const h=82+section.items.length*25;
 let s='<g><rect class="card" x="'+x+'" y="'+y+'" width="'+width+'" height="'+h+'" rx="17"/>';
 s+='<rect class="num-bg" x="'+(x+18)+'" y="'+(y+18)+'" width="36" height="27" rx="8"/>'+txt(x+36,y+36,section.number,'num','middle');
 s+=txt(x+68,y+36,short(section.title,39),'heading')+txt(x+width-18,y+36,section.items.length+' TOPICS','count','end');
 s+='<line class="divider" x1="'+(x+18)+'" y1="'+(y+58)+'" x2="'+(x+width-18)+'" y2="'+(y+58)+'"/>';
 section.items.forEach((item,i)=>{const indent=Math.min(item.depth,3)*16;s+='<circle class="dot '+(item.depth?'nested':'')+'" cx="'+(x+25+indent)+'" cy="'+(y+78+i*25)+'" r="'+(item.depth?2.5:3.5)+'"/>'+txt(x+39+indent,y+82+i*25,short(item.title,52-item.depth*3),item.depth?'nested-topic':'topic');});
 return s+'</g>';
}
const sections=directories(root).filter(n=>/^\d{2}[-_]/.test(n)).map(name=>({number:name.slice(0,2),title:name.replace(/^\d{2}[-_]/,'').replace(/[-_]+/g,' ').replace(/\b([a-z])/g,m=>m.toUpperCase()),items:flatten(scan(path.join(root,name)))}));
if(!sections.length)throw new Error('No numbered section folders found; existing map was not changed.');
const W=1440,margin=32,gap=24,cols=3,cw=(W-margin*2-gap*2)/3,rowGap=24,rowHeights=[],placements=[];
sections.forEach((section,i)=>{const row=Math.floor(i/cols),col=i%cols,h=82+section.items.length*25;rowHeights[row]=Math.max(rowHeights[row]||0,h);placements.push({section,row,x:margin+col*(cw+gap)});});
const ys=[];let nextY=132;rowHeights.forEach((h,i)=>{ys[i]=nextY;nextY+=h+rowGap;});
const H=nextY-rowGap+32,count=sections.reduce((n,s)=>n+s.items.length,0);
let svg='<?xml version="1.0" encoding="UTF-8"?>\n';
svg+='<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'" role="img" aria-labelledby="title desc">';
svg+='<title id="title">Blockchain Concepts — automatic knowledge map</title><desc id="desc">'+sections.length+' sections and '+count+' documented topics.</desc>';
svg+='<defs><linearGradient id="accent"><stop stop-color="#35c98a"/><stop offset="1" stop-color="#7ee0b5"/></linearGradient></defs><rect width="100%" height="100%" fill="#0d1117" rx="22"/><rect x="32" y="26" width="5" height="58" rx="2.5" fill="url(#accent)"/>';
svg+=txt(54,51,'BLOCKCHAIN KNOWLEDGE MAP','main')+txt(54,77,sections.length+' learning sections · '+count+' documented topics · generated from repository structure','sub')+txt(1408,48,'0xSix9 / BLOCKCHAIN-CONCEPTS','note','end');
svg+='<line x1="32" y1="100" x2="1408" y2="100" stroke="#30363d"/>';
for(const p of placements)svg+=card(p.section,p.x,ys[p.row],cw);
svg+=txt(32,H-14,'Auto-generated from numbered folders and topic README.md files · Push a new concept to refresh this map','foot');
svg+='<style>text{font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}.main{fill:#f0f6fc;font-size:24px;font-weight:750;letter-spacing:1.1px}.sub{fill:#8b949e;font-size:13px}.note{fill:#6e7681;font-size:10px;font-weight:650;letter-spacing:1.5px}.card{fill:#161b22;stroke:#30363d;stroke-width:1.2}.num-bg{fill:#203a31;stroke:#2b6d50}.num{fill:#7ee0b5;font-size:11px;font-weight:700}.heading{fill:#f0f6fc;font-size:14.5px;font-weight:650}.count{fill:#6e7681;font-size:9px;font-weight:700;letter-spacing:1px}.divider{stroke:#30363d}.dot{fill:#35c98a}.dot.nested{fill:#8b949e}.topic{fill:#c9d1d9;font-size:12.5px;font-weight:500}.nested-topic{fill:#8b949e;font-size:11.5px}.foot{fill:#6e7681;font-size:10.5px}</style></svg>\n';
fs.mkdirSync(path.dirname(output),{recursive:true});fs.writeFileSync(output,svg,'utf8');
console.log('Generated '+path.relative(root,output)+': '+sections.length+' sections, '+count+' topics.');
