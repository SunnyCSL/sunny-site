(function(){
  var btns = document.querySelectorAll('.chip');
  var apps = document.querySelectorAll('.app');
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      btns.forEach(function(x){ x.setAttribute('aria-pressed','false'); });
      b.setAttribute('aria-pressed','true');
      var f = b.dataset.filter;
      apps.forEach(function(a){
        a.hidden = !(f === 'all' || a.dataset.cat === f);
      });
    });
  });
})();
