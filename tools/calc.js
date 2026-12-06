
window.FB=(function(){
  var MAIN='https://free-bizdocs.com';
  function yen(n){ n=Math.round(n); var s=Math.abs(n).toLocaleString('ja-JP'); return (n<0?'−':'')+'¥'+s; }
  function num(el){ var v=parseFloat(String(el.value).replace(/[^0-9.\-]/g,'')); return isNaN(v)?0:v; }
  function b64e(str){ return btoa(unescape(encodeURIComponent(str))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''); }
  function invoiceLink(items,extra,camp){ var p={it:items}; if(extra) for(var k in extra) p[k]=extra[k]; return MAIN+'/invoice?utm_source=calc&utm_medium=satellite&utm_campaign='+(camp||'calc')+'#p='+b64e(JSON.stringify(p)); }
  function seg(id,cb){ var w=document.getElementById(id); if(!w) return; w.addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b)return; w.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false');}); b.setAttribute('aria-pressed','true'); cb(b.dataset.v); }); }
  function segVal(id){ var b=document.querySelector('#'+id+' button[aria-pressed="true"]'); return b?b.dataset.v:null; }
  function fmtNum(el){ el.addEventListener('blur',function(){ var v=num(el); if(el.value!=='') el.value=v.toLocaleString('ja-JP'); }); el.addEventListener('focus',function(){ el.value=String(num(el)||''); }); }
  function roundBy(v,mode){ return mode==='ceil'?Math.ceil(v):mode==='round'?Math.round(v):Math.floor(v); }
  function gensen(amount){ var base=Math.floor(amount); if(base<=1000000) return Math.floor(base*0.1021); return Math.floor((base-1000000)*0.2042)+102100; }
  return {yen:yen,num:num,invoiceLink:invoiceLink,seg:seg,segVal:segVal,fmtNum:fmtNum,roundBy:roundBy,gensen:gensen,MAIN:MAIN};
})();
