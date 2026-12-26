/* Gillion — the street scene under the question.
   An original little high roller rides along a street. Every point moves him forward and drops coins into his money bag.
   Each rank swaps in a better ride and a richer skyline: skateboard, scooter, hot hatch, convertible, supercar, gold parade car. */
(function (root) {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var W = 390, H = 130, GROUND = 106, AX = 132;            // viewBox size, road surface, where the ride sits
  var INK = '#09090C', SKIN = '#FFD45C', NECK = '#E3B340', COIN = '#FFE07A', COIND = '#C7981D', WHITE = '#F4F1E9', HAIR = '#7A4A22';
  var HOT = '#FF2E6C', ICE = '#35E0FF', GOLD = '#FFC83D', VIO = '#7B5CFF', SUIT = '#2C2C3C';
  var FIT = ['#7C798F', HOT, ICE, SUIT, VIO, GOLD];
  // sky top, sky bottom, far buildings, their windows, near props, road, lane paint
  var PAL = [
    ['#0B0B12', '#17151F', '#1C1A27', '#34314A', '#2A2838', '#121118', '#3A384A'],
    ['#10081A', '#341033', '#241431', '#FF2E6C', '#3A1B45', '#15101C', '#5B3A66'],
    ['#06101C', '#0E3247', '#0F2637', '#35E0FF', '#18384C', '#0C141C', '#3A6C84'],
    ['#24103F', '#FF6A5A', '#2A1444', '#FFC83D', '#3B1B55', '#1A1024', '#8A5A9A'],
    ['#090730', '#4322A8', '#161350', '#C9BBFF', '#241E72', '#0E0C28', '#6F63C9'],
    ['#2B1B00', '#FFB52E', '#3B2903', '#FFE07A', '#5A3F06', '#1F1502', '#C7981D']
  ];
  var uid = 0;

  function el(name, attrs, parent) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function html(tag, cls, parent, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; if (parent) parent.appendChild(e); return e; }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

  /* The face, drawn around (60,52) with a 29 radius. Same character as the corner icon: hair and headwear change with rank. */
  function face(st) {
    var s = '<circle cx="31" cy="55" r="6.5" fill="' + SKIN + '"/><circle cx="89" cy="55" r="6.5" fill="' + SKIN + '"/><circle cx="60" cy="52" r="29" fill="' + SKIN + '"/>';
    if (st === 4 || st === 5) s += '<circle cx="31" cy="60" r="2.6" fill="' + ICE + '"/>';
    if (st === 0) s += '<path d="M33 42 C31 26 44 20 50 26 C52 16 66 16 68 25 C76 18 90 26 87 42 C78 34 68 38 60 33 C52 38 42 34 33 42 Z" fill="' + HAIR + '"/>';
    if (st === 1) s += '<path d="M31 47 C31 14 89 14 89 47 Z" fill="' + ICE + '"/><rect x="29" y="40" width="62" height="10" rx="5" fill="' + WHITE + '"/>';
    if (st === 2) s += '<path d="M32 44 C34 16 86 16 88 44 C82 34 74 37 68 31 C62 37 52 32 46 37 C40 33 36 38 32 44 Z" fill="' + HAIR + '"/>';
    if (st >= 3) s += '<path d="M31 45 C32 12 88 12 89 45 C78 28 50 25 31 45 Z" fill="' + HAIR + '"/>';
    if (st === 5) s += '<path d="M35 30 L39 0 L50 17 L60 -8 L70 17 L81 0 L85 30 Z" fill="' + COIN + '" stroke="' + COIND + '" stroke-width="2.5" stroke-linejoin="round"/><circle cx="60" cy="-8" r="4" fill="' + HOT + '"/><circle cx="39" cy="0" r="3" fill="' + ICE + '"/><circle cx="81" cy="0" r="3" fill="' + ICE + '"/>';
    if (st === 3 || st === 4) s += '<path d="M35 45 H85 V51 C85 62 65 62 63 52 H57 C55 62 35 62 35 51 Z" fill="' + INK + '"/><path d="M40 48 h9 M68 48 h9" stroke="#fff" stroke-width="2" opacity=".35" stroke-linecap="round"/>';
    else s += '<circle cx="49" cy="51" r="4.8" fill="' + INK + '"/><circle cx="71" cy="51" r="4.8" fill="' + INK + '"/><circle cx="50.6" cy="49.4" r="1.6" fill="#fff"/><circle cx="72.6" cy="49.4" r="1.6" fill="#fff"/>';
    if (st === 0) s += '<path d="M42 41 l10 4 M78 41 l-10 4" stroke="' + INK + '" stroke-width="2.6" stroke-linecap="round"/><path d="M50 69 Q60 62 70 69" fill="none" stroke="' + INK + '" stroke-width="3.2" stroke-linecap="round"/>';
    else if (st === 1) s += '<path d="M51 65 Q62 71 70 62" fill="none" stroke="' + INK + '" stroke-width="3.2" stroke-linecap="round"/>';
    else if (st === 5) s += '<path d="M46 61 Q60 81 74 61 Z" fill="' + INK + '" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/><path d="M50 63.5 Q60 68 70 63.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>';
    else s += '<path d="M48 63 Q60 75 72 63" fill="none" stroke="' + INK + '" stroke-width="3.2" stroke-linecap="round"/>';
    return s;
  }
  function head(st, x, y, sc) { return '<g class="hd" transform="translate(' + x + ' ' + y + ') scale(' + sc + ') translate(-60 -52)">' + face(st) + '</g>'; }
  function wheel(x, r, hub, white) {
    return '<g transform="translate(' + x + ' ' + (-r) + ')"><g class="spin" data-r="' + r + '">'
      + '<circle r="' + r + '" fill="#0B0B10"/>' + (white ? '<circle r="' + (r - 1.6) + '" fill="none" stroke="' + WHITE + '" stroke-width="1.8"/>' : '')
      + '<circle r="' + (r * 0.52).toFixed(1) + '" fill="' + hub + '"/><path d="M' + (-r * 0.5).toFixed(1) + ' 0 H' + (r * 0.5).toFixed(1) + ' M0 ' + (-r * 0.5).toFixed(1) + ' V' + (r * 0.5).toFixed(1) + '" stroke="#0B0B10" stroke-width="1.6"/>'
      + '</g></g>';
  }
  /* The money bag: dark sack with a gold level that rises as the total grows. */
  function bag(id, x, y, sc) {
    var body = 'M43 34 C17 52 8 86 17 106 C26 126 94 126 103 106 C112 86 103 52 77 34 Z';
    var g = '<text x="60" y="96" text-anchor="middle" font-family="Unbounded,Arial Black,sans-serif" font-weight="900" font-size="40" ';
    return '<g class="bagpos" transform="translate(' + x + ' ' + y + ') scale(' + sc + ') translate(-60 -122)"><g class="bagpump">'
      + '<defs><clipPath id="' + id + '"><path d="' + body + '"/></clipPath></defs>'
      + '<path d="M45 30 C36 16 48 6 57 15 L60 19 L63 15 C72 6 84 16 75 30 Z" fill="#8D7430"/>'
      + '<path d="' + body + '" fill="#1E1D27"/>' + g + 'fill="' + COIND + '" opacity=".5">G</text>'
      + '<g clip-path="url(#' + id + ')"><g class="lvl"><rect x="0" y="122" width="120" height="110" fill="' + GOLD + '"/>'
      + '<path d="M0 124 q10 -11 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 v4 h-120 Z" fill="' + COIN + '"/></g></g>'
      + g + 'fill="' + INK + '" opacity=".5">G</text>'
      + '<path d="' + body + '" fill="none" stroke="' + COIND + '" stroke-width="5"/><rect x="40" y="26" width="40" height="11" rx="5.5" fill="' + COIND + '"/>'
      + '<g class="heap"><ellipse cx="46" cy="24" rx="11" ry="5" fill="' + COIN + '" stroke="' + COIND + '" stroke-width="2"/><ellipse cx="70" cy="20" rx="11" ry="5" fill="' + COIN + '" stroke="' + COIND + '" stroke-width="2"/><ellipse cx="58" cy="13" rx="11" ry="5" fill="' + COIN + '" stroke="' + COIND + '" stroke-width="2"/></g>'
      + '</g></g>';
  }

  /* Six rides. Each is drawn around its ground point (0,0), facing right. bagAt = where coins land. */
  function rides(pre) {
    var r = [], s;
    // 0 Broke: skateboard, hoodie, the bag riding on the tail
    s = '<path d="M-34 -13 Q-30 -8 -24 -8 H24 Q30 -8 34 -13" fill="none" stroke="' + HOT + '" stroke-width="4" stroke-linecap="round"/>'
      + wheel(-19, 4, WHITE) + wheel(19, 4, WHITE)
      + '<path d="M-3 -34 L-9 -10 M3 -34 L11 -10" stroke="#3A3848" stroke-width="6" stroke-linecap="round"/>'
      + '<path d="M-13 -10 h9 M7 -10 h10" stroke="' + WHITE + '" stroke-width="4" stroke-linecap="round"/>'
      + '<path d="M-11 -58 Q-11 -62 -7 -62 H7 Q11 -62 11 -58 V-34 Q11 -31 8 -31 H-8 Q-11 -31 -11 -34 Z" fill="' + FIT[0] + '"/>'
      + '<path d="M-9 -54 L-17 -40 M9 -54 L18 -42" stroke="' + FIT[0] + '" stroke-width="5.5" stroke-linecap="round"/>'
      + '<rect x="-4" y="-47" width="8" height="7" rx="1.5" fill="#5A5770"/>'
      + head(0, 0, -73, 0.4) + bag(pre + 'b0', -26, -11, 0.17);
    r.push({ svg: s, bagAt: [-26, -24], tail: [-36, -8], headAt: [0, -86], tall: 90 });
    // 1 Hustler: scooter
    s = wheel(-24, 8.5, WHITE) + wheel(26, 8.5, WHITE)
      + '<path d="M-40 -13 C-40 -29 -30 -33 -18 -33 L-3 -33 C1 -33 3 -30 3 -26 L3 -15 L15 -15 L23 -42 L30 -42 L23 -10 L-40 -10 Z" fill="' + ICE + '"/>'
      + '<path d="M-40 -13 C-40 -20 -37 -25 -32 -28 L-18 -14 Z" fill="#1FB4D2"/>'
      + '<rect x="-24" y="-39" width="23" height="6.5" rx="3.2" fill="' + SUIT + '"/>'
      + '<path d="M21 -44 h13" stroke="' + SUIT + '" stroke-width="3.5" stroke-linecap="round"/><circle cx="31" cy="-36" r="3.4" fill="' + GOLD + '"/>'
      + '<path d="M-8 -39 L9 -17" stroke="#3A3848" stroke-width="6" stroke-linecap="round"/><path d="M6 -16 h10" stroke="' + WHITE + '" stroke-width="4" stroke-linecap="round"/>'
      + '<path d="M-19 -39 L-4 -39 L3 -60 Q4 -64 0 -64 L-12 -64 Q-16 -64 -17 -60 Z" fill="' + FIT[1] + '"/>'
      + '<path d="M-1 -57 L24 -44" stroke="' + FIT[1] + '" stroke-width="5.5" stroke-linecap="round"/>'
      + head(1, -5, -76, 0.4) + bag(pre + 'b1', -37, -33, 0.2);
    r.push({ svg: s, bagAt: [-37, -50], tail: [-44, -12], headAt: [-5, -90], tall: 93 });
    // 2 Baller: hot hatch, bag strapped to the roof
    s = '<path d="M-56 -12 L-56 -27 Q-56 -33 -50 -34 L-38 -36 L-26 -54 Q-24 -57 -20 -57 L14 -57 Q18 -57 21 -54 L35 -37 L50 -34 Q56 -33 56 -27 L56 -12 Z" fill="' + VIO + '"/>'
      + '<path d="M-56 -22 H56 V-17 H-56 Z" fill="' + HOT + '"/>'
      + '<path d="M-22 -52 L-32 -38 L-5 -38 L-5 -52 Z M0 -52 L0 -38 L29 -38 L18 -52 Z" fill="#0C1020"/><path d="M-20 -50 l-7 10 M3 -50 l0 10" stroke="#fff" stroke-width="1.5" opacity=".18"/>'
      + '<rect x="50" y="-31" width="6" height="5" rx="1.5" fill="' + COIN + '"/><rect x="-56" y="-31" width="4" height="5" rx="1" fill="' + HOT + '"/>'
      + '<path d="M-44 -12 a14 14 0 0 1 28 0 Z M18 -12 a14 14 0 0 1 28 0 Z" fill="#0B0B10"/>'
      + wheel(-30, 10.5, COIN) + wheel(32, 10.5, COIN)
      + head(2, 13, -47, 0.27) + '<path d="M20 -38 q8 2 10 9" fill="none" stroke="' + FIT[2] + '" stroke-width="4.5" stroke-linecap="round"/>'
      + '<path d="M-34 -57 h34" stroke="#0B0B10" stroke-width="2.5" stroke-linecap="round"/>' + bag(pre + 'b2', -16, -58, 0.2);
    r.push({ svg: s, bagAt: [-16, -76], tail: [-58, -15], headAt: [13, -58], tall: 84 });
    // 3 Millionaire: pink convertible
    s = '<path d="M-66 -12 L-66 -23 Q-66 -30 -57 -31 L-24 -34 L32 -34 Q52 -33 62 -25 Q66 -22 66 -17 L66 -12 Z" fill="' + HOT + '"/>'
      + '<path d="M-66 -19 H66 V-15 H-66 Z" fill="#C81F52"/>'
      + '<path d="M24 -34 L13 -49 L18 -49 L33 -34 Z" fill="' + ICE + '" opacity=".75"/>'
      + '<rect x="-17" y="-43" width="9" height="11" rx="3" fill="#7A1233"/>'
      + '<path d="M-70 -36 h16 v3 h-16 Z M-62 -33 v5" fill="#C81F52" stroke="#C81F52" stroke-width="2"/>'
      + '<rect x="60" y="-27" width="6" height="5" rx="2" fill="' + COIN + '"/>'
      + '<path d="M-53 -12 a14 14 0 0 1 28 0 Z M26 -12 a14 14 0 0 1 28 0 Z" fill="#0B0B10"/>'
      + wheel(-39, 10.5, WHITE) + wheel(40, 10.5, WHITE)
      + '<path d="M-12 -34 Q-12 -49 1 -49 Q14 -49 14 -34 Z" fill="' + FIT[3] + '"/><path d="M-3 -49 L1 -40 L5 -49 Z" fill="' + WHITE + '"/>'
      + '<path d="M9 -43 L24 -37" stroke="' + FIT[3] + '" stroke-width="5" stroke-linecap="round"/>'
      + head(3, 1, -61, 0.36) + bag(pre + 'b3', -42, -32, 0.24);
    r.push({ svg: s, bagAt: [-42, -54], tail: [-70, -15], headAt: [1, -74], tall: 78 });
    // 4 Billionaire: ice-blue supercar with a big wing
    s = '<path d="M-68 -12 L-68 -25 L-59 -31 L-28 -35 L-8 -48 Q-4 -50 2 -50 L14 -50 Q23 -49 31 -42 L62 -27 Q70 -23 70 -17 L70 -12 Z" fill="' + ICE + '"/>'
      + '<path d="M-68 -18 L70 -18 L70 -12 L-68 -12 Z" fill="#0B0B10"/><path d="M-30 -22 h30 l-6 -6 h-22 Z" fill="#0B0B10" opacity=".55"/>'
      + '<path d="M-5 -46 L-22 -36 L27 -36 L17 -46 Z" fill="#0C1020"/>'
      + '<path d="M-74 -42 h22 v4 h-22 Z" fill="#0B0B10"/><path d="M-66 -38 v8 M-58 -38 v7" stroke="#0B0B10" stroke-width="2.5"/>'
      + '<path d="M58 -27 l9 3 -1 3 -10 -3 Z" fill="' + COIN + '"/>'
      + '<path d="M-55 -12 a15 15 0 0 1 30 0 Z M27 -12 a15 15 0 0 1 30 0 Z" fill="#0B0B10"/>'
      + wheel(-40, 11.5, VIO) + wheel(42, 11.5, VIO)
      + head(4, 6, -43, 0.25) + bag(pre + 'b4', -43, -34, 0.26);
    r.push({ svg: s, bagAt: [-43, -58], tail: [-72, -15], headAt: [6, -52], tall: 68 });
    // 5 Gillionaire: gold parade car, crown, a bag that no longer closes
    s = '<path d="M-74 -12 L-74 -31 Q-74 -38 -66 -38 L34 -38 L54 -36 Q68 -34 73 -25 L74 -12 Z" fill="' + GOLD + '"/>'
      + '<path d="M-74 -20 H74 V-12 H-74 Z" fill="#D6A41D"/><path d="M-70 -27 H60" stroke="' + COIN + '" stroke-width="2.2" stroke-linecap="round"/>'
      + '<path d="M28 -38 L19 -55 L24 -55 L35 -38 Z" fill="' + WHITE + '" opacity=".75"/>'
      + '<path d="M66 -33 v10 M70 -31 v9 M62 -34 v11" stroke="#8D6A0C" stroke-width="2" stroke-linecap="round"/>'
      + '<text x="55" y="-39" font-family="Unbounded,Arial Black,sans-serif" font-weight="900" font-size="10" fill="' + WHITE + '">G</text>'
      + '<path d="M-58 -12 a15 15 0 0 1 30 0 Z M31 -12 a15 15 0 0 1 30 0 Z" fill="#6E5208"/>'
      + wheel(-43, 11.5, GOLD, true) + wheel(46, 11.5, GOLD, true)
      + '<path d="M-13 -38 Q-13 -55 1 -55 Q15 -55 15 -38 Z" fill="' + FIT[5] + '" stroke="#D6A41D" stroke-width="1.5"/><path d="M-3 -55 L1 -45 L5 -55 Z" fill="' + WHITE + '"/><path d="M-0.5 -53 h3 l1.5 9 -3 4 -3 -4 Z" fill="' + HOT + '"/>'
      + '<g class="wave"><path d="M11 -49 L24 -64" stroke="' + FIT[5] + '" stroke-width="5" stroke-linecap="round"/><circle cx="25" cy="-66" r="3.6" fill="' + SKIN + '"/></g>'
      + head(5, 1, -68, 0.36) + bag(pre + 'b5', -46, -36, 0.32);
    r.push({ svg: s, bagAt: [-46, -66], tail: [-76, -15], headAt: [1, -88], tall: 94 });
    return r;
  }

  /* One tile (390 wide) of far skyline, and one tile of street props per rank. */
  function skyline() {
    var xs = [0, 26, 44, 80, 98, 132, 150, 188, 214, 240, 276, 300, 338, 362, 390], hs = [34, 52, 28, 60, 40, 72, 30, 48, 64, 36, 56, 26, 44, 58], s = '', i;
    for (i = 0; i < hs.length; i++) {
      var x = xs[i], w = xs[i + 1] - x - 2, top = GROUND - hs[i];
      s += '<rect class="far" x="' + x + '" y="' + top + '" width="' + w + '" height="' + hs[i] + '"/>';
      for (var yy = top + 6; yy < GROUND - 6; yy += 9) for (var xx = x + 4; xx < x + w - 4; xx += 7) if (((xx * 7 + yy * 13 + i * 5) % 11) < 4) s += '<rect class="win" x="' + xx + '" y="' + yy + '" width="3" height="4"/>';
    }
    return s;
  }
  function props(st) {
    var s = '';
    if (st === 0) s = '<path class="pl" d="M70 106 V58 q0 -6 8 -6 h10" fill="none" stroke-width="3"/><circle class="glow flick" cx="90" cy="54" r="4.5"/>'
      + '<rect class="prop" x="232" y="88" width="15" height="18" rx="2"/><path class="pl" d="M229 88 h21" stroke-width="3" fill="none"/>'
      + '<path class="pl" d="M320 106 V70" stroke-width="3" fill="none"/><rect class="prop" x="310" y="60" width="20" height="13" rx="2"/><text class="sign" x="320" y="70" text-anchor="middle" font-size="8">BUS</text>';
    if (st === 1) s = '<path class="pl" d="M64 106 V52" stroke-width="3" fill="none"/><rect class="prop" x="42" y="38" width="46" height="18" rx="3"/><text class="neon" x="65" y="51" text-anchor="middle" font-size="11">CASH</text>'
      + '<rect class="prop" x="236" y="80" width="40" height="20" rx="3"/><path class="prop" d="M232 80 l8 -9 h32 l8 9 Z"/><circle cx="246" cy="103" r="4" fill="#0B0B10"/><circle cx="268" cy="103" r="4" fill="#0B0B10"/><text class="sign" x="256" y="94" text-anchor="middle" font-size="8">TACOS</text>';
    if (st === 2) s = '<path class="pl" d="M56 106 V60 M106 106 V60" stroke-width="3" fill="none"/><rect class="prop" x="44" y="32" width="74" height="30" rx="3"/><text class="neon" x="81" y="52" text-anchor="middle" font-size="13">BALLER</text>'
      + '<path class="pl" d="M300 106 V56" stroke-width="3" fill="none"/><rect class="prop" x="293" y="40" width="14" height="30" rx="4"/><circle cx="300" cy="47" r="3.2" fill="#FF2E6C"/><circle cx="300" cy="55" r="3.2" fill="#FFC83D"/><circle cx="300" cy="63" r="3.2" fill="#35E0FF"/>';
    if (st === 3) { [60, 196, 318].forEach(function (x, i) { var h = [50, 62, 44][i]; s += '<path class="pl" d="M' + x + ' 106 q-4 -' + (h / 2) + ' 2 -' + h + '" fill="none" stroke-width="3.5"/>'
      + '<path class="leaf" d="M' + (x + 2) + ' ' + (106 - h) + ' q-18 -10 -28 2 M' + (x + 2) + ' ' + (106 - h) + ' q18 -10 28 2 M' + (x + 2) + ' ' + (106 - h) + ' q-12 -18 -24 -12 M' + (x + 2) + ' ' + (106 - h) + ' q12 -18 24 -12 M' + (x + 2) + ' ' + (106 - h) + ' q0 -18 -4 -24" fill="none" stroke-width="3.5" stroke-linecap="round"/>'; });
    }
    if (st === 4) s = '<path class="beam" d="M80 106 L40 0 L64 0 Z M290 106 L316 0 L340 0 Z"/><rect class="prop" x="170" y="34" width="34" height="72" rx="2"/><path class="prop" d="M162 34 h50 v-4 h-50 Z"/><text class="neon" x="187" y="27" text-anchor="middle" font-size="9">H</text>'
      + '<path class="pl" d="M70 106 V70 M300 106 V70" stroke-width="2.5" fill="none"/><circle class="glow" cx="70" cy="68" r="3.5"/><circle class="glow" cx="300" cy="68" r="3.5"/>';
    if (st === 5) s = '<path class="beam" d="M96 106 L50 0 L82 0 Z M96 106 L112 0 L144 0 Z M300 106 L262 0 L292 0 Z M300 106 L322 0 L352 0 Z"/>'
      + '<path class="prop" d="M176 106 V40 L198 22 L220 40 V106 Z"/><text class="neon" x="198" y="66" text-anchor="middle" font-size="26">G</text>'
      + '<path class="prop" d="M60 106 v-20 h12 v20 Z M324 106 v-20 h12 v20 Z"/><circle class="glow" cx="66" cy="80" r="5"/><circle class="glow" cx="330" cy="80" r="5"/>';
    return s;
  }

  function create(container, opts) {
    opts = opts || {};
    var id = 'gs' + (++uid) + '-';
    container.classList.add('gscene');
    container.textContent = '';
    var svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, preserveAspectRatio: 'xMinYMax slice', 'aria-hidden': 'true' }, container);
    var R = rides(id), i;
    var m = '<defs><linearGradient id="' + id + 'sky" x1="0" y1="0" x2="0" y2="1"><stop class="s1" offset="0"/><stop class="s2" offset="1"/></linearGradient>'
      + '<g id="' + id + 'far">' + skyline() + '</g></defs>'
      + '<rect class="skyr" x="0" y="-80" width="' + W + '" height="' + (GROUND + 80) + '" fill="url(#' + id + 'sky)"/>'
      + '<g class="stars">';
    for (i = 0; i < 26; i++) m += '<circle cx="' + ((i * 139 + i * i * 17 + 23) % W) + '" cy="' + (((i * 61 + i * i * 7) % 62) - 10) + '" r="' + (i % 3 === 0 ? 1.1 : 0.7) + '" class="st' + (i % 3) + '"/>';
    m += '</g><g class="jet" style="opacity:0"><path d="M0 0 l26 -3 l8 -8 h4 l-3 9 l10 0 l5 -5 h3 l-2 7 l-2 3 l-49 3 Z" fill="' + WHITE + '"/><path d="M-70 1 H-2" stroke="' + WHITE + '" stroke-width="1.2" opacity=".5"/></g>'
      + '<circle class="sun" cx="286" cy="98" r="30"/><g class="fw"></g>'
      + '<g class="L far"><use href="#' + id + 'far"/><use href="#' + id + 'far" x="' + W + '"/></g>';
    m += '<g class="L mid">';
    for (i = 0; i < 6; i++) m += '<g class="set set' + i + '">' + props(i) + '<g transform="translate(' + W + ' 0)">' + props(i) + '</g></g>';
    m += '</g><rect class="road" x="0" y="' + GROUND + '" width="' + W + '" height="' + (H - GROUND) + '"/><rect class="curb" x="0" y="' + GROUND + '" width="' + W + '" height="1.6"/>'
      + '<g class="L lane">';
    for (i = 0; i < 12; i++) m += '<rect class="dash" x="' + (i * 65) + '" y="' + (GROUND + 12) + '" width="32" height="2.4" rx="1.2"/>';
    m += '</g><g class="lines" style="opacity:0"><path d="M10 78 h46 M0 90 h30 M22 66 h26" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".5"/></g>'
      + '<g class="puffs"></g><g class="shadow"><ellipse cx="' + AX + '" cy="' + (GROUND + 1.5) + '" rx="56" ry="3.2" fill="#000" opacity=".4"/></g>'
      + '<g class="car" transform="translate(' + AX + ' ' + GROUND + ')"><g class="bob">';
    for (i = 0; i < 6; i++) m += '<g class="ride ride' + i + '" style="display:none">' + R[i].svg + '</g>';
    m += '</g></g><g class="coins"></g><g class="floats"></g><g class="conf"></g>';
    svg.innerHTML = m;

    var tag = html('span', 'gs-tag', container), bubble = html('div', 'gs-bubble', container), banner = html('div', 'gs-banner', container), nxt = html('span', 'gs-next', container);
    var ruler = html('div', 'gs-ruler', container), fill = html('i', 'gs-fill', ruler), ranks = opts.ranks || [], max = opts.max || 800;
    ranks.forEach(function (rk, k) { if (k) { var t = html('b', '', ruler); t.style.left = (100 * rk.min / max) + '%'; } });
    var dot = html('u', 'gs-dot', ruler);

    var q = function (sel) { return svg.querySelector(sel); }, qa = function (sel) { return Array.prototype.slice.call(svg.querySelectorAll(sel)); };
    var layers = { far: q('.L.far'), mid: q('.L.mid'), lane: q('.L.lane') }, car = q('.car'), bob = q('.bob'), lines = q('.lines'), coinsG = q('.coins'), floats = q('.floats'), puffs = q('.puffs'), conf = q('.conf'), fwG = q('.fw'), jet = q('.jet');
    var rideEls = qa('.ride'), spins = qa('.spin'), lvls = qa('.lvl'), heaps = qa('.heap');
    var st = -1, total = 0, shown = 0, off = 0, v = 0, idle = opts.idle == null ? 16 : opts.idle, last = 0, raf = 0, running = false, ang = 0, t0 = 0, timers = [], fwTimer = 0, jetTimer = 0;
    var reduce = false; try { reduce = root.matchMedia && root.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}

    function later(fn, ms) { var t = setTimeout(function () { timers.splice(timers.indexOf(t), 1); fn(); }, ms); timers.push(t); return t; }
    function anim(node, frames, o) { try { return node.animate(frames, o); } catch (e) { return null; } }
    function palette(k) {
      var p = PAL[k], names = ['--s1', '--s2', '--far', '--win', '--prop', '--road', '--lane'];
      for (var j = 0; j < names.length; j++) container.style.setProperty(names[j], p[j]);
      container.dataset.rank = k;
    }
    function level(frac) {
      var y = (-90 * clamp(frac, 0, 1)).toFixed(1);
      lvls.forEach(function (n) { n.style.transform = 'translateY(' + y + 'px)'; });
      heaps.forEach(function (n) { n.style.opacity = frac >= 0.97 ? 1 : 0; });
    }
    function labels() {
      var rk = ranks[st] || { name: '' }, up = ranks[st + 1];
      tag.textContent = rk.name;
      nxt.textContent = up ? (up.min - total) + ' to ' + up.name : 'Top of the world';
      fill.style.transform = 'scaleX(' + clamp(total / max, 0, 1) + ')';
      dot.style.left = (100 * clamp(total / max, 0, 1)) + '%';
    }
    function showRide(k, drop) {
      rideEls.forEach(function (n, j) { n.style.display = j === k ? '' : 'none'; });
      if (drop && !reduce) {
        anim(rideEls[k], [{ transform: 'translateY(-46px) scale(.82)', opacity: 0 }, { transform: 'translateY(3px) scale(1.04)', opacity: 1, offset: 0.62 }, { transform: 'translateY(0) scale(1)', opacity: 1 }], { duration: 520, easing: 'cubic-bezier(.2,.9,.3,1)' });
        dust();
      }
    }
    function dust() {
      for (var j = 0; j < 6; j++) (function (j) {
        var c = el('circle', { cx: AX - 44 + j * 18, cy: GROUND - 2, r: 5, fill: '#fff', opacity: '.0' }, puffs);
        var a = anim(c, [{ transform: 'translate(0,0) scale(.4)', opacity: 0.5 }, { transform: 'translate(' + ((j - 2.5) * 9) + 'px,-12px) scale(1.7)', opacity: 0 }], { duration: 520, easing: 'ease-out' });
        if (a) a.onfinish = function () { c.remove(); }; else c.remove();
      })(j);
    }
    function smoke() {
      var tail = R[Math.max(0, st)].tail;
      for (var j = 0; j < 4; j++) (function (j) {
        var c = el('circle', { cx: AX + tail[0], cy: GROUND + tail[1], r: 4, fill: '#8A879A', opacity: '0' }, puffs);
        var a = anim(c, [{ transform: 'translate(0,0) scale(.5)', opacity: 0.75 }, { transform: 'translate(' + (-16 - j * 9) + 'px,' + (-10 - j * 6) + 'px) scale(2.2)', opacity: 0 }], { duration: 900, delay: j * 130, easing: 'ease-out', fill: 'backwards' });
        if (a) a.onfinish = function () { c.remove(); }; else c.remove();
      })(j);
    }
    function pump() {
      var b = rideEls[st] && rideEls[st].querySelector('.bagpump');
      if (b) anim(b, [{ transform: 'scale(1)' }, { transform: 'scale(1.22,.86)', offset: 0.3 }, { transform: 'scale(.94,1.08)', offset: 0.65 }, { transform: 'scale(1)' }], { duration: 300, easing: 'ease-out' });
    }
    function coins(pts, from, to, done) {
      var n = clamp(Math.round(pts / 12), 2, 9), ride = R[st], bx = AX + ride.bagAt[0], by = GROUND + ride.bagAt[1], landed = 0, step = (to - from) / n;
      for (var j = 0; j < n; j++) (function (j) {
        var sx = bx + 40 + ((j * 37) % 150), sy = -14 - ((j * 23) % 26);
        var c = el('g', { opacity: '0' }, coinsG);
        c.innerHTML = '<circle r="5.4" fill="' + COIN + '" stroke="' + COIND + '" stroke-width="1.8"/><path d="M-1.6 -2.2 h3.2 M-1.6 2.2 h3.2 M0 -2.2 v4.4" stroke="' + COIND + '" stroke-width="1.3" stroke-linecap="round"/>';
        var a = anim(c, [{ transform: 'translate(' + sx + 'px,' + sy + 'px) rotate(0deg)', opacity: 1 }, { transform: 'translate(' + ((sx + bx) / 2 + 12) + 'px,' + (by - 44) + 'px) rotate(200deg)', opacity: 1, offset: 0.55 },
          { transform: 'translate(' + bx + 'px,' + by + 'px) rotate(360deg)', opacity: 1 }], { duration: 620, delay: j * 85, easing: 'cubic-bezier(.4,0,.7,1)', fill: 'backwards' });
        var land = function () { c.remove(); landed++; shown = from + step * landed; level(shown / max); pump(); if (landed === n && done) done(); };
        if (a) a.onfinish = land; else land();
      })(j);
    }
    function floater(text, cls) {
      var ride = R[Math.max(0, st)], t = el('text', { x: Math.max(52, AX + ride.bagAt[0] - 4), y: GROUND + ride.bagAt[1] - 6, 'text-anchor': 'end', class: 'gs-plus ' + (cls || '') }, floats);
      t.textContent = text;
      var a = anim(t, [{ transform: 'translateY(8px) scale(.6)', opacity: 0 }, { transform: 'translateY(-6px) scale(1.15)', opacity: 1, offset: 0.25 }, { transform: 'translateY(-26px) scale(1)', opacity: 0 }], { duration: 1500, easing: 'ease-out' });
      if (a) a.onfinish = function () { t.remove(); }; else later(function () { t.remove(); }, 900);
    }
    function confetti(colors) {
      for (var j = 0; j < 26; j++) (function (j) {
        var x = 20 + ((j * 61) % 350), c = el('rect', { x: -2.5, y: -4, width: 5, height: 8, rx: 1, fill: colors[j % colors.length], opacity: '0' }, conf);
        var a = anim(c, [{ transform: 'translate(' + x + 'px,-12px) rotate(0deg)', opacity: 1 }, { transform: 'translate(' + (x + ((j % 5) - 2) * 14) + 'px,' + (GROUND + 6) + 'px) rotate(' + (360 + j * 40) + 'deg)', opacity: 0.9 }],
          { duration: 1100 + (j % 6) * 110, delay: (j % 7) * 55, easing: 'cubic-bezier(.3,.2,.6,1)', fill: 'backwards' });
        if (a) a.onfinish = function () { c.remove(); }; else c.remove();
      })(j);
    }
    function firework() {
      var cx = 40 + Math.random() * 310, cy = 8 + Math.random() * 44, col = [HOT, ICE, COIN, WHITE, VIO][Math.floor(Math.random() * 5)], g = el('g', {}, fwG), s = '';
      for (var k = 0; k < 10; k++) { var a = k * Math.PI / 5; s += '<path d="M' + (cx + Math.cos(a) * 3).toFixed(1) + ' ' + (cy + Math.sin(a) * 3).toFixed(1) + ' L' + (cx + Math.cos(a) * 15).toFixed(1) + ' ' + (cy + Math.sin(a) * 15).toFixed(1) + '" stroke="' + col + '" stroke-width="2" stroke-linecap="round"/>'; }
      g.innerHTML = s; g.style.transformOrigin = cx + 'px ' + cy + 'px';
      var an = anim(g, [{ transform: 'scale(.2)', opacity: 1 }, { transform: 'scale(1.25)', opacity: 1, offset: 0.6 }, { transform: 'scale(1.5)', opacity: 0 }], { duration: 820, easing: 'ease-out' });
      if (an) an.onfinish = function () { g.remove(); }; else g.remove();
    }
    function flyJet() {
      if (reduce || !running) return;
      var y = 12 + Math.random() * 20;
      anim(jet, [{ transform: 'translate(-90px,' + y + 'px)', opacity: 1 }, { transform: 'translate(' + (W + 90) + 'px,' + (y - 10) + 'px)', opacity: 1 }], { duration: 5200, easing: 'linear' });
    }
    function extras() {
      clearInterval(fwTimer); clearInterval(jetTimer); fwTimer = jetTimer = 0;
      if (reduce || !running) return;
      if (st >= 5) { firework(); fwTimer = setInterval(firework, 620); }
      if (st >= 4) { later(flyJet, 900); jetTimer = setInterval(flyJet, 9000); }
    }
    function say(text, kind, ms) {
      bubble.textContent = text; bubble.dataset.kind = kind || '';
      layout();
      var room = container.clientHeight - bubble.offsetHeight - 4;
      if (parseFloat(bubble.style.bottom) > room) bubble.style.bottom = Math.max(8, room) + 'px';
      bubble.classList.remove('on'); void bubble.offsetWidth; bubble.classList.add('on');
      clearTimeout(say.t); say.t = setTimeout(function () { bubble.classList.remove('on'); }, ms || 1700);
    }
    function hush() { clearTimeout(say.t); bubble.classList.remove('on'); }
    /* Overlays are HTML, so they have to follow the SVG's scale (the art is anchored bottom-left and cropped on the right and top). */
    function layout() {
      var w = container.clientWidth, h = container.clientHeight; if (!w || !h) return;
      var sc = Math.max(w / W, h / H), ride = R[Math.max(0, st)], hd = ride.headAt;
      var room = h / sc - (H - GROUND) - 5, k = Math.min(1, room / ride.tall);        // units of sky above the road
      car.setAttribute('transform', 'translate(' + AX + ' ' + GROUND + ') scale(' + k.toFixed(3) + ')');
      bubble.style.left = Math.round((AX + (hd[0] + 15) * k) * sc) + 'px';
      bubble.style.bottom = Math.round((H - GROUND - (hd[1] + 13) * k) * sc) + 'px';
      bubble.style.maxWidth = Math.max(110, Math.round(w - (AX + (hd[0] + 15) * k) * sc - 8)) + 'px';
    }
    function promote(k) {
      if (opts.banner === false) return confetti(k >= 5 ? [COIN, GOLD, WHITE] : [HOT, ICE, GOLD, WHITE, VIO]);
      banner.textContent = ''; html('small', '', banner, k >= 5 ? 'Jackpot' : 'New ride'); html('b', '', banner, (ranks[k] || {}).name || '');
      banner.dataset.rank = k; banner.classList.remove('on'); void banner.offsetWidth; banner.classList.add('on');
      confetti(k >= 5 ? [COIN, GOLD, WHITE] : [HOT, ICE, GOLD, WHITE, VIO]);
    }
    function rankOf(t) { var r = 0; for (var j = 0; j < ranks.length; j++) if (t >= ranks[j].min) r = j; return r; }

    /* set(total): jump straight to a state (round start, resume). */
    function set(t) {
      timers.forEach(clearTimeout); timers = []; coinsG.textContent = ''; floats.textContent = ''; conf.textContent = '';
      total = shown = t; st = rankOf(t); palette(st); showRide(st, false); level(t / max); labels(); hush(); banner.classList.remove('on'); extras(); layout();
    }
    /* score(pts, newTotal): the earn animation. Coins fly in, the ride surges forward, and a new rank swaps the ride. */
    function score(pts, newTotal, o) {
      o = o || {};
      var from = total, was = st, now = rankOf(newTotal);
      total = newTotal; labels();
      if (!(pts > 0)) { v = 0; smoke(); floater('+0', 'zero'); if (o.say) say(o.say, 'zero', 2200); return; }
      if (reduce) { shown = total; level(total / max); if (now !== was) { st = now; palette(st); showRide(st, false); } return; }
      v = clamp(90 + pts * 3.2, 110, 420);
      floater('+' + pts, pts >= 100 ? 'top' : '');
      if (o.say) say(o.say, pts >= 100 ? 'top' : 'good', 2100);
      coins(pts, from, total, function () {
        if (now === was) return;
        later(function () { st = now; palette(st); showRide(st, true); level(total / max); labels(); promote(st); extras(); layout(); v = Math.max(v, 260); }, 140);
      });
    }
    function frame(ts) {
      if (!running) return;
      if (!last) last = ts;
      var dt = Math.min(0.05, (ts - last) / 1000); last = ts; t0 += dt;
      v += (idle - v) * Math.min(1, dt * 1.5);
      off += v * dt;
      layers.far.setAttribute('transform', 'translate(' + (-(off * 0.14) % W).toFixed(2) + ' 0)');
      layers.mid.setAttribute('transform', 'translate(' + (-(off * 0.5) % W).toFixed(2) + ' 0)');
      layers.lane.setAttribute('transform', 'translate(' + (-off % 65).toFixed(2) + ' 0)');
      ang += v * dt;
      for (var j = 0; j < spins.length; j++) if (spins[j].parentNode.parentNode.style.display !== 'none') spins[j].setAttribute('transform', 'rotate(' + ((ang / (+spins[j].dataset.r) * 57.3) % 360).toFixed(1) + ')');
      var surge = clamp((v - idle) / 300, 0, 1);
      bob.setAttribute('transform', 'translate(' + (surge * 14).toFixed(2) + ' ' + (Math.sin(t0 * (5 + surge * 9)) * (0.7 + surge)).toFixed(2) + ') rotate(' + (-surge * 2.2).toFixed(2) + ')');
      lines.style.opacity = surge > 0.25 ? Math.min(1, surge * 1.4) : 0;
      raf = requestAnimationFrame(frame);
    }
    function start() { if (running) return; running = true; last = 0; if (!reduce) raf = requestAnimationFrame(frame); extras(); }
    function stop() { running = false; cancelAnimationFrame(raf); clearInterval(fwTimer); clearInterval(jetTimer); fwTimer = jetTimer = 0; }

    set(opts.total || 0);
    return { set: set, score: score, say: say, hush: hush, start: start, stop: stop, layout: layout, el: container };
  }

  root.GillionScene = { create: create, face: face };
})(typeof window !== 'undefined' ? window : this);
