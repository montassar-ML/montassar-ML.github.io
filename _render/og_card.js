// Social card and favicon (resvg-js + STIX Two Text TTFs). Run from a folder with fonts/stix/*.ttf.

const fs = require('fs'); const { Resvg } = require('@resvg/resvg-js');
const fontFiles = ['fonts/stix/stix400.ttf','fonts/stix/stix600.ttf'];
const img = fs.readFileSync('/home/user/montassar-ml.github.io/assets/img/research/sac-cn.png').toString('base64');
const og = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630">
<defs><radialGradient id="g" cx="80%" cy="20%" r="90%"><stop offset="0" stop-color="#1F3A68"/><stop offset=".5" stop-color="#14213D"/><stop offset="1" stop-color="#0B1426"/></radialGradient>
<clipPath id="c"><rect x="720" y="150" width="420" height="330" rx="16"/></clipPath></defs>
<rect width="1200" height="630" fill="url(#g)"/>
<text x="70" y="250" font-family="STIX Two Text" font-weight="600" font-size="54" fill="#F3EFE6">Montassar T. Bouzidi</text>
<rect x="70" y="280" width="70" height="4" rx="2" fill="#D9B779"/>
<text font-family="STIX Two Text" font-size="28" fill="#D5DBE5"><tspan x="70" y="345">Computational chemist designing catalysts</tspan><tspan x="70" y="385">and porous materials for clean hydrogen</tspan></text>
<text x="70" y="520" font-family="STIX Two Text" font-size="24" fill="#D9B779">Gas Processing Center, Qatar University</text>
<rect x="720" y="150" width="420" height="330" rx="16" fill="#FFFFFF"/>
<image x="722" y="170" width="416" height="234" clip-path="url(#c)" xlink:href="data:image/png;base64,${img}"/>
<text x="930" y="455" text-anchor="middle" font-family="STIX Two Text" font-style="italic" font-size="18" fill="#5C6470">Ni single atom on g-C₃N₄, rendered from coordinates</text>
</svg>`;
fs.writeFileSync('/home/user/montassar-ml.github.io/assets/img/og-card.png', new Resvg(og, {fitTo:{mode:'width',value:1200}, font:{fontFiles, loadSystemFonts:false, defaultFontFamily:'STIX Two Text'}}).render().asPng());
const fav = `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256"><rect width="256" height="256" rx="48" fill="#14213D"/>
<text x="128" y="170" text-anchor="middle" font-family="STIX Two Text" font-weight="600" font-size="128" fill="#F3EFE6">MB</text>
<circle cx="210" cy="52" r="18" fill="#D9B779"/></svg>`;
fs.writeFileSync('/home/user/montassar-ml.github.io/assets/img/favicon.png', new Resvg(fav, {fitTo:{mode:'width',value:256}, font:{fontFiles, loadSystemFonts:false, defaultFontFamily:'STIX Two Text'}}).render().asPng());
