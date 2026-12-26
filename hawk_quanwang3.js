// 全网优化版 Hawk模块 v1.0.0
var HOST="https://teenxy.com";
var UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Safari/604.1";
var CATS=[["search/Nikia","Nikia"],["categories/asian","亚洲"],["categories/russian","俄罗斯"],["categories/blonde","金发"],["categories/brunette","美女"],["categories/amateur","素人"],["categories/lesbian","双人"],["categories/close-up","特写"],["categories/creampie","内射"]];
function clean(s){return String(s||"").replace(/<[^>]+>/g," ").replace(/&amp;/g,"&").replace(/\s+/g," ").trim();}
async function fetchText(url){var r=await $http.get(url,{headers:{"User-Agent":UA},responseType:"text",timeout:15000});return String(r.data||"");}
function parseList(html){
  var items=[],seen={},re=/href="(\/videos\/(\d+)\/[^"]+)"[^>]*>[\s\S]{0,600}?(?:alt="([^"]+)"|title="([^"]+)")/g,m;
  while((m=re.exec(html))!==null){
    var id=m[2]; if(seen[id])continue; seen[id]=1;
    var title=clean(m[3]||m[4]||"视频"+id);
    if(/teen|school|college|young girl|little girl/i.test(title))continue;
    var g=Math.floor(Number(id)/1000);
    items.push({id:id,title:title,aspectRatio:1.5,poster:"https://icdn04.teenxy.com/"+g+"/"+id+"/preview_360p.mp4.jpg",ref:{id:id,url:HOST+m[1]}});
    if(items.length>=40)break;
  }
  return items;
}
async function home(params,context){
  var cats=CATS.map(function(c){return{id:c[0],name:c[1]};});
  var items=parseList(await fetchText(HOST+"/search/Nikia/"));
  return{categories:cats,items:items};
}
async function category(params,context){
  var page=Number(params&&params.page)||1;
  var cid=String(params.categoryId||"search/Nikia");
  var url=HOST+"/"+cid+"/"; if(page>1)url+=page+"/";
  return{items:parseList(await fetchText(url)),page:page};
}
async function search(params,context){
  var kw=String(params.keyword||params.query||"Nikia");
  return{items:parseList(await fetchText(HOST+"/search/"+encodeURIComponent(kw)+"/"))};
}
async function detail(params,context){
  var ref=params&&params.ref?params.ref:{};
  var id=String(ref.id||params.itemId||"");
  var url=String(ref.url||"");
  var title="视频"+id;
  if(url){var html=await fetchText(url);var t=html.match(/<title>([^<]+)/);if(t)title=clean(t[1].replace(/- TEENXY.*$/,""));}
  var g=Math.floor(Number(id)/1000);
  return{id:id,title:title,summary:title,genres:[],actors:[],mediaType:"movie",url:url,poster:"https://icdn04.teenxy.com/"+g+"/"+id+"/preview_360p.mp4.jpg",
    sources:[{id:"main",name:"播放",episodes:[{id:id+"-1",name:"正片",ref:{id:id,url:url}}]}]};
}
async function resolve(params,context){
  var ref=params&&params.ref?params.ref:{};
  var url=String(ref.url||"");
  var html=await fetchText(url);
  var m=html.match(/get_file[^"']+\.mp4[^"']*/);
  if(!m)throw new Error("播放地址没找到");
  var gf=m[0].replace(/&amp;/g,"&"); if(gf.indexOf("http")!==0)gf=HOST+"/"+gf.replace(/^\//,"");
  var r=await $http.get(gf,{headers:{"User-Agent":UA,"Referer":url},responseType:"text",timeout:15000});
  var text=String(r.data||"");
  var finalUrl=(r.url||gf);
  if(text.indexOf("#EXTINF")>=0)return{url:finalUrl,headers:{"User-Agent":UA},type:"direct",format:"hls"};
  var lines=text.split("\n"),best="";
  for(var i=0;i<lines.length;i++){if(lines[i].indexOf("720p")>=0&&lines[i].indexOf(".m3u8")>=0)best=lines[i].trim();}
  if(!best)for(var j=0;j<lines.length;j++){if(lines[j].indexOf(".m3u8")>=0)best=lines[j].trim();}
  if(best&&best.indexOf("http")!==0){var base=finalUrl.substring(0,finalUrl.lastIndexOf("/")+1);best=base+best;}
  if(!best)throw new Error("播放列表没找到");
  try{
    var pr=await $http.get(best,{headers:{"User-Agent":UA},responseType:"text",timeout:15000});
    var pl=String(pr.data||"");
    if(pl.indexOf("#EXTM3U")===0){
      var base2=best.substring(0,best.lastIndexOf("/")+1);
      pl=pl.split("\n").map(function(l){l=l.trim();if(l&&l.charAt(0)!=="#"&&l.indexOf("http")!==0)return base2+l;return l;}).join("\n");
      var bytes=new TextEncoder().encode(pl);
      var file=await $file.create(); await file.write(0,bytes);
      var localUrl=await $file.save(file,{key:"quanwang:"+String(ref.id||""),extension:"m3u8"});
      return{url:localUrl,headers:{},type:"direct",format:"file"};
    }
  }catch(e){}
  return{url:best,headers:{"User-Agent":UA},type:"direct",format:"hls"};
}
var hawk={apiVersion:3,type:"source",meta:{id:"com.quanwang.optimized",name:"全网优化版",category:"video",version:"1.0.2",author:"千问",description:"TEENXY Nikia/亚洲/俄罗斯等分类，搜索播放。",readme:"## 使用说明\n- 无需登录，点分类看，搜索搜。",icon:"https://teenxy.com/favicon.ico",homepage:"https://teenxy.com"},
configSchema:[],capabilities:["home","category","search","detail","resolve"],home:home,category:category,search:search,detail:detail,resolve:resolve};
globalThis.hawk=hawk;
