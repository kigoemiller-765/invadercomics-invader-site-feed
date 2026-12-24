/* ===== iv cover hosting :: source js/iv-covers.js in kigoemiller-765/invadercomics-invader-site-feed ===== */
/* Lunar's image server went down 2026-12-24. Any cover still linked to it is swapped for Invader's own copy. */
(function () {
  var B = 'https://images.squarespace-cdn.com/content/v1/61d3b988d4d786087dbcddaf/', Q = '?format=750w', G = 'https://cdn.jsdelivr.net/gh/kigoemiller-765/invadercomics-invader-site-feed@main/covers/';
  var M = {
 '0127MP1053': 'd7274094-49af-4bbc-abe6-b89d68598c89/The+Digger+Eyes+of+the+Devil+TP+cover+0127MP1053.jpg',
 '0127MP1057': 'b17bef68-054a-465f-be62-c1246c841fd0/Father+Figure+1+Cover+A+Daniel+Hillyard+0127MP1057.jpg',
 '0226MP0931': '84af85a7-987a-430e-9ee2-318b130dba3a/01-cover-0226MP0931.jpg',
 '0326MP0870': '8b57b0df-6851-4c2c-ba77-15e36784f6d1/01-cover-0326MP0870x.jpg',
 '0526MP0994': 'd7b3149f-17a8-40f7-b769-5d218af27918/60887064191200411+CVR+A.jpg',
 '0626MP0928': '4367ceed-5501-4b84-b366-3d584a3c0cc1/9798896607052+Cvr+A.jpg',
 '0626MP0995': '4c8c94c1-3b20-4ab3-b627-b1dc234f1b49/785034957772+00111%28CvrA%29+Large.jpeg',
 '0626MP8002': 'bdab1548-9ca7-4a73-8d63-a96c46dd35b4/02-cover-the-digger-1-second-printing.jpg',
 '0725MP611': 'ac81dc58-d51e-43e8-b31c-7ada710a533c/01-cover-0725MP611.jpg',
 '0726MP1066': 'a6643e5e-8855-4653-96b4-d3f72a196bde/Devil%27s+Class+-+78503495779600111.jpg',
 '0826MP1119': 'e6bfb0b2-21d1-43d5-974e-adaa46fc5269/01-cover-0826MP1119.jpg',
 '0826MP1134': 'e68a73b2-d7ec-4a92-b43f-642b40b26a20/Witchmaster+Cover+spread.jpg',
 '0925MP0813': 'fdf4feca-261c-4b09-acec-ac9fc23bc279/01-cover-0925MP0813.jpg',
 '0925MP0826': 'dc9c261f-8ead-4f2c-9bbe-9a7415dd1be2/FINAL_DIH_1-3_FULL_FOR_DIGITAL_020225_COMPRESSED-1.jpg',
 '0926MP0978': '34529964-b1eb-4c5b-8d1c-20ad8f2cf78c/INVADER+-NORTHEAST+P1.jpg',
 '0926MP0979': '1d2b49c6-f22d-4f9c-b336-9045c9f39e25/01-cover-0926MP0979.jpg',
 '1025MP0808': '85a80202-6890-491f-9331-8861e612e71a/01-cover-1025MP0808.jpg',
 '1026MP1020': '7c4cbfe8-38aa-4ccb-8cf0-9bee52bec16e/Nosferatu+-+new+cover.png',
 '1026MP1036': '5e42df75-f772-4d6a-ba50-1886bb511901/01-cover-1026MP1036.jpg',
 '1225MP0855': '9d5b9421-4f72-418b-bec7-4105f686e6e0/FIRST+WAVE.jpg',
 '1226MP0956': 'c8a3a17d-0931-418b-8b6c-5a3e6a732f6e/01-cover-1226MP0956.jpg'
};
  var RE = /^https?:\/\/media\.lunardistribution\.com\/images\/covers\/(?:large\/)?(\w+)\.jpg/i;
  function fix(i) {
    var s = i.getAttribute('src') || i.getAttribute('data-src') || '', m = s.match(RE);
    if (!m) return;
    var c = m[1].toUpperCase(), u = c === '1026MP1017' ? G + c + '.jpg' : M[c] ? B + M[c] + Q : null;
    if (!u) return;
    if (i.hasAttribute('data-src')) i.setAttribute('data-src', u);
    i.src = u;
  }
  function run() { [].slice.call(document.querySelectorAll('img[src*="media.lunardistribution.com"], img[data-src*="media.lunardistribution.com"]')).forEach(fix); }
  run();
  document.addEventListener('DOMContentLoaded', run);
  try { new MutationObserver(run).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['src', 'data-src'] }); } catch (e) {}
})();
