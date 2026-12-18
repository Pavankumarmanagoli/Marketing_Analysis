import {BRAND_ORDER,finite} from './catalog-models.js';
// Familiar business names cover the earlier benchmark list and this catalog's additional beef products.
export const CUTS=[
 ['Denver',['Denver / Zabuton']],['Bavette',['Bavette / flap']],['Beef bacon',['Beef bacon']],['Beef belly',['Beef belly / navel']],['Beef share',['Bulk beef share']],['Bone-in rib steak',[]],['Brisket',['Brisket']],['Burger patties',['Burger patties']],['Chuck roast',['Chuck roast']],['Filet',['Filet mignon']],['Filet tips',['Filet tips']],['Flanken short ribs',[]],['Flat iron',['Flat iron']],['Ground beef',['Ground beef']],['Mixed bundle',['Mixed bundle']],['Picanha',['Picanha']],['Prime rib roast',['Prime rib roast']],['Ribeye',['Ribeye']],['Short ribs',['Short ribs']],['Sirloin',['Top sirloin / baseball']],['Sirloin tips',['Sirloin tips']],['Stew beef',[]],['Stir-fry beef',[]],['Strip',['New York strip']],['Tomahawk',['Tomahawk']],['Tri-tip',['Tri-tip']],['Whole tenderloin',['Tenderloin roast']],
 ['Beef sticks',['Beef sticks']],['Strip end cuts',['Strip end cut']],['Brisket flat',['Brisket flat']],['Brisket point',['Brisket point']],['Porterhouse',['Porterhouse']],['T-bone',['T-bone']],['Hanger',['Hanger']],['Skirt',['Skirt']],['Ribeye cap',['Ribeye cap']],['Ribeye filet',['Ribeye filet']],['Flank',['Flank']],['Teres major',['Teres major']],['Beef hot dogs',['Beef hot dogs']],['Beef jerky',['Beef jerky']],['Beef tallow',['Beef tallow']],['Beef fat',['Beef fat']],['Jerky and stick combination',['Jerky and stick combination']]
].map(([label,keys])=>({id:label.toLowerCase(),label,keys}));
export const CORE_CUTS=['ground beef','burger patties','chuck roast','brisket','short ribs','sirloin','filet','ribeye'];
export function cutRows(data,id,{includeRestricted=false}={}){
 const cut=CUTS.find(c=>c.id===id);if(!cut)return [];
 return data.offers.filter(r=>{
  if((r.species!=='Beef'&&!(id==='mixed bundle'&&r.species==='Mixed'))||(!includeRestricted&&r.restricted_offer))return false;
  const t=r.title+' '+r.variant;
  if(id==='bone-in rib steak')return r.cut==='Ribeye'&&(r.bone==='Bone-in'||/cowboy/i.test(r.title));
  if(id==='prime rib roast'&&r.cut==='Tomahawk'&&/roast/i.test(r.title))return true;
  if(id==='flanken short ribs')return /flanken|korean[ -]style|cross[ -]cut/i.test(t)&&r.cut==='Short ribs';
  if(id==='stew beef')return /stew/i.test(t);
  if(id==='stir-fry beef')return /stir[ -]?fry/i.test(t);
  if(!cut.keys.includes(r.cut))return false;
  if(id==='whole tenderloin'&&/half|petite|mini/i.test(t))return false;
  const rawCategories=['denver','bavette','brisket','filet','filet tips','flat iron','picanha','ribeye','short ribs','sirloin','sirloin tips','strip','tomahawk','tri-tip','whole tenderloin','strip end cuts','brisket flat','brisket point','porterhouse','t-bone','hanger','skirt','ribeye cap','ribeye filet','flank','teres major'];
  if(rawCategories.includes(id)&&/slices|sliced|smoked|corned|cooked/i.test(t))return false;
  if(id==='ribeye'&&(r.bone==='Bone-in'||/cowboy/i.test(r.title)))return false;
  if(id==='tomahawk'&&/roast/i.test(r.title))return false;
  if(['ribeye','strip'].includes(id)&&['Roast','Sliced'].includes(r.form))return false;
  return true;
 });
}
export function bounds(row){
 if(finite(row.standard_usd_lb))return {low:row.standard_usd_lb,high:row.standard_usd_lb};
 if(finite(row.standard_usd_lb_low)&&finite(row.standard_usd_lb_high))return {low:row.standard_usd_lb_low,high:row.standard_usd_lb_high};
 return null;
}
export function selectedOffer(data,cutId,brand){
 const all=cutRows(data,cutId).filter(r=>r.brand===brand);
 const candidates=all.filter(r=>r.available!==false&&bounds(r));
 candidates.sort((a,b)=>bounds(a).low-bounds(b).low||bounds(a).high-bounds(b).high||a.title.localeCompare(b.title)||a.id.localeCompare(b.id));
 if(candidates.length)return {row:candidates[0],...bounds(candidates[0]),status:'priced',offers:all.length};
 return {row:null,low:null,high:null,status:all.length?(all.some(r=>r.available!==false)?'Weight not verified':'Listed out of stock'):'No matching listing in this snapshot',offers:all.length};
}
export function comparisonModel(data,selection='core'){
 const cuts=selection==='core'?CORE_CUTS.map(id=>CUTS.find(c=>c.id===id)):selection==='all'?CUTS:CUTS.filter(c=>c.id===selection);
 return {cuts,series:BRAND_ORDER.map(brand=>({brand,points:cuts.map(cut=>({cut,...selectedOffer(data,cut.id,brand)}))}))};
}
// Deliberately break lines at missing prices; never infer or interpolate a missing offer.
export function lineSegments(points){const segments=[];let current=[];for(const p of points){if(p.row){current.push(p);}else if(current.length){segments.push(current);current=[];}}if(current.length)segments.push(current);return segments;}
