
function toggleTheme(){
  var t=document.documentElement;
  t.dataset.theme=t.dataset.theme==='dark'?'light':'dark';
  localStorage.setItem('theme',t.dataset.theme);
}
document.documentElement.dataset.theme=localStorage.getItem('theme')||'light';
document.querySelectorAll('.coll').forEach(function(el){
  el.addEventListener('click',function(){
    this.classList.toggle('open');
    var c=this.nextElementSibling;
    if(c)c.classList.toggle('show');
  });
});


var searchInput=document.getElementById('search-input');
var searchResults=document.getElementById('search-results');
if(searchInput&&typeof SEARCH_DATA!=='undefined'){
  searchInput.addEventListener('input',function(){
    var q=this.value.toLowerCase().trim();
    if(q.length<2){searchResults.innerHTML='';return;}
    var words=q.split(/\s+/);
    var hits=[];
    SEARCH_DATA.forEach(function(item){
      var text=(item.n+' '+item.d+' '+(item.s||'')).toLowerCase();
      var score=0;
      words.forEach(function(w){if(text.indexOf(w)>=0)score++;});
      if(score>0)hits.push({item:item,score:score});
    });
    hits.sort(function(a,b){return b.score-a.score;});
    var html='';
    hits.slice(0,40).forEach(function(h){
      var i=h.item;
      html+='<div class="card"><h3><a href="'+i.u+'">'+i.n+'</a> <span class="tag">'+i.t+'</span></h3>';
      if(i.d)html+='<div class="desc">'+i.d+'</div>';
      if(i.m)html+='<div class="meta">'+i.m+'</div>';
      html+='</div>';
    });
    if(!html)html='<div class="desc">No results</div>';
    searchResults.innerHTML=html;
  });
}
