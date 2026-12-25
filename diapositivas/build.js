// =============================================================
//  Generador de diapositivas — MetodosInvestigacion-Lab-MX
//  Uso:  node build.js            (todas)
//        node build.js 3 4        (solo capítulos 3 y 4)
//  Requiere: pptxgenjs, react, react-dom, react-icons, sharp
// =============================================================
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");
const { applyTheme } = require("./apply_theme.js");

const THEME = {
  name: "Metodologia ENMH",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "2B2B2B", lt1: "FFFFFF", dk2: "6C1D45", lt2: "F4E9EE",
    accent1: "6C1D45", accent2: "B38E5D", accent3: "1F6F6B", accent4: "B5651D",
    accent5: "6B6B6B", accent6: "F8F2E8", hlink: "6C1D45", folHlink: "B38E5D",
  },
};
const HEX = THEME.colors;
const W = 13.333, H = 7.5, MX = 0.6;

// ---------- íconos ----------
const iconCache = {};
async function icono(nombre, color) {
  const k = nombre + color;
  if (iconCache[k]) return iconCache[k];
  const Comp = fa[nombre] || fa.FaStar;
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return (iconCache[k] = "image/png;base64," + buf.toString("base64"));
}

function nuevaPresentacion(cap) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.author = "Dr. Daniel Jiménez Alcantar";
  pres.company = "ENMH-IPN";
  pres.title = `Metodología de la investigación · Capítulo ${cap.numero}. ${cap.titulo}`;
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;
  const pie = `Metodología de la investigación y estadística I · Cap. ${cap.numero}`;

  pres.defineSlideMaster({
    title: "CONTENIDO",
    background: { color: C.background1 },
    objects: [
      { text: { text: pie, options: { x: MX, y: 7.0, w: 8, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
      { placeholder: { options: { name: "title", type: "title", x: MX, y: 0.35, w: W - 2 * MX, h: 0.85,
          fontFace: THEME.headFontFace, fontSize: 30, bold: true, color: C.text2, valign: "middle", align: "left", margin: 0 }, text: "" } },
    ],
    slideNumber: { x: W - MX - 0.6, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: C.accent2, align: "right" },
  });
  pres.defineSlideMaster({ title: "PORTADA", background: { color: C.text2 }, objects: [] });
  pres.defineSlideMaster({
    title: "OSCURA",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: MX + 0.4, y: 0.7, w: W - 2 * MX - 0.8, h: 1.0,
          fontFace: THEME.headFontFace, fontSize: 34, bold: true, color: C.background1, valign: "middle", align: "left", margin: 0 }, text: "" } },
    ],
    slideNumber: { x: W - MX - 0.6, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: C.accent2, align: "right" },
  });
  return { pres, C };
}

const T = (s, txt, o) => s.addText(txt, Object.assign({ isTextBox: true, fontFace: THEME.bodyFontFace, margin: 0, valign: "top" }, o));

// ---------- constructores de diapositivas ----------
const B = {};

B.portada = async ({ s, C, cap }) => {
  // diagrama de dispersión con su tendencia (motivo del libro)
  const x0 = 8.9, y0 = 5.2;
  s.addShape("line", { x: x0, y: y0, w: 3.7, h: 0, line: { color: C.background1, width: 1.5, transparency: 40 }, objectName: "motivo-eje-x" });
  s.addShape("line", { x: x0, y: 2.1, w: 0, h: 3.1, line: { color: C.background1, width: 1.5, transparency: 40 }, objectName: "motivo-eje-y" });
  s.addShape("line", { x: x0 + 0.2, y: 2.5, w: 3.3, h: 2.4, flipV: true, line: { color: C.accent2, width: 3 }, objectName: "motivo-tendencia" });
  [[0.35, 0.5], [0.7, 0.9], [1.0, 0.6], [1.3, 1.35], [1.65, 1.15], [1.95, 1.8], [2.3, 1.55], [2.6, 2.25], [2.95, 2.1], [3.3, 2.75]].forEach(([dx, dy], i) =>
    s.addShape("ellipse", { x: x0 + dx - 0.1, y: y0 - dy - 0.1, w: 0.2, h: 0.2, fill: { color: C.background1, transparency: 20 }, line: { type: "none" }, objectName: `motivo-punto-${i}` }));
  T(s, "INSTITUTO POLITÉCNICO NACIONAL · ESCUELA NACIONAL DE MEDICINA Y HOMEOPATÍA",
    { x: MX + 0.4, y: 0.6, w: 9, h: 0.35, fontSize: 12, color: C.accent2, bold: true, charSpacing: 1 });
  T(s, `${cap.unidad} · Capítulo ${cap.numero}`, { x: MX + 0.4, y: 2.0, w: 7.5, h: 0.45, fontSize: 18, color: C.accent2 });
  T(s, cap.titulo, { x: MX + 0.4, y: 2.5, w: 7.6, h: 1.9, fontSize: 38, bold: true, color: C.background1, fontFace: THEME.headFontFace, valign: "middle" });
  T(s, cap.subtitulo, { x: MX + 0.4, y: 4.5, w: 7.4, h: 0.9, fontSize: 18, color: C.background2 });
  T(s, "Dr. Daniel Jiménez Alcantar", { x: MX + 0.4, y: 6.2, w: 7, h: 0.4, fontSize: 16, bold: true, color: C.background1 });
  T(s, "Metodología de la investigación y estadística I · Manual del alumno", { x: MX + 0.4, y: 6.6, w: 8, h: 0.35, fontSize: 12, color: C.accent2 });
};

B.objetivos = async ({ s, C, d }) => {
  s.addText(d.titulo || "Al terminar esta clase podrás…", { placeholder: "title" });
  const n = d.items.length, h = Math.min(1.0, 5.2 / n);
  d.items.forEach((it, i) => {
    const y = 1.55 + i * h;
    s.addShape("ellipse", { x: MX, y: y + (h - 0.6) / 2, w: 0.6, h: 0.6, fill: { color: C.accent2 }, line: { type: "none" }, objectName: `obj-num-${i}` });
    T(s, String(i + 1), { x: MX, y: y + (h - 0.6) / 2, w: 0.6, h: 0.6, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, it, { x: MX + 0.9, y, w: 11.2, h, fontSize: 19, color: C.text1, valign: "middle" });
  });
};

B.definicion = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  s.addShape("roundRect", { x: MX, y: 1.55, w: 7.7, h: 4.9, fill: { color: C.background2 }, line: { type: "none" }, rectRadius: 0.12, objectName: "def-tarjeta" });
  T(s, d.termino.toUpperCase(), { x: MX + 0.45, y: 1.85, w: 6.8, h: 0.45, fontSize: 15, bold: true, color: C.accent2, charSpacing: 2 });
  T(s, d.texto, { x: MX + 0.45, y: 2.4, w: 6.8, h: 3.3, fontSize: 24, color: C.text2, fontFace: THEME.headFontFace, valign: "middle" });
  if (d.fuente) T(s, d.fuente, { x: MX + 0.45, y: 5.85, w: 6.8, h: 0.4, fontSize: 13, italic: true, color: C.accent5 });
  T(s, "Palabras clave", { x: 8.75, y: 1.6, w: 4, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  d.claves.forEach((k, i) => {
    const y = 2.15 + i * 0.85;
    s.addShape("roundRect", { x: 8.75, y, w: 3.95, h: 0.65, fill: { color: i % 2 ? C.accent2 : C.text2 }, line: { type: "none" }, rectRadius: 0.32, objectName: `def-clave-${i}` });
    T(s, k, { x: 8.75, y, w: 3.95, h: 0.65, fontSize: 16, bold: true, color: C.background1, align: "center", valign: "middle" });
  });
};

B.tarjetas = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const n = d.tarjetas.length;
  const cols = n <= 4 ? n : 3, rows = Math.ceil(n / cols);
  const gap = 0.3, top = d.intro ? 2.2 : 1.55;
  if (d.intro) T(s, d.intro, { x: MX, y: 1.4, w: W - 2 * MX, h: 0.65, fontSize: 17, color: C.text1, valign: "middle" });
  const cw = (W - 2 * MX - gap * (cols - 1)) / cols;
  const ch = (6.75 - top - gap * (rows - 1)) / rows;
  const colores = [C.text2, C.accent2, C.accent3, C.accent4];
  const hex = [HEX.dk2, HEX.accent2, HEX.accent3, HEX.accent4];
  for (let i = 0; i < n; i++) {
    const t = d.tarjetas[i], c = i % cols, r = Math.floor(i / cols);
    const x = MX + c * (cw + gap), y = top + r * (ch + gap);
    s.addShape("roundRect", { x, y, w: cw, h: ch, fill: { color: C.background2 }, line: { type: "none" }, rectRadius: 0.1, objectName: `tarjeta-${i}` });
    const compacta = rows > 1;
    const isz = compacta ? 0.55 : 0.8;
    s.addShape("ellipse", { x: x + 0.3, y: y + 0.3, w: isz, h: isz, fill: { color: colores[i % 4] }, line: { type: "none" }, objectName: `tarjeta-icono-fondo-${i}` });
    s.addImage({ data: await icono(t.icono || "FaStar", "FFFFFF"), x: x + 0.3 + isz * 0.22, y: y + 0.3 + isz * 0.22, w: isz * 0.56, h: isz * 0.56, altText: t.titulo, objectName: `tarjeta-icono-${i}` });
    if (compacta) {
      T(s, t.titulo, { x: x + 0.3 + isz + 0.2, y: y + 0.3, w: cw - isz - 0.8, h: isz, fontSize: 17, bold: true, color: C.text2, valign: "middle" });
      T(s, t.texto, { x: x + 0.3, y: y + 0.3 + isz + 0.15, w: cw - 0.6, h: ch - isz - 0.7, fontSize: 17, color: C.text1 });
    } else {
      T(s, t.titulo, { x: x + 0.3, y: y + 1.3, w: cw - 0.6, h: 0.75, fontSize: 19, bold: true, color: C.text2, valign: "middle" });
      T(s, t.texto, { x: x + 0.3, y: y + 2.1, w: cw - 0.6, h: ch - 2.3, fontSize: n === 4 ? 17 : 19, color: C.text1 });
    }
  }
};

B.tabla = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const filas = [d.encabezado.map((t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 }, fontSize: 15 } }))];
  d.filas.forEach((f, i) => filas.push(f.map((t, j) => ({ text: t, options: {
    fontSize: d.tam || 14, color: j === 0 ? HEX.dk2 : HEX.dk1, bold: j === 0, fill: { color: i % 2 ? HEX.lt1 : HEX.lt2 } } }))));
  const ancho = W - 2 * MX;
  const cols = d.anchos ? d.anchos.map((a) => a * ancho) : null;
  s.addTable(filas, { x: MX, y: 1.5, w: ancho, colW: cols, fontFace: THEME.bodyFontFace, border: { type: "solid", pt: 0.75, color: "FFFFFF" },
    valign: "middle", margin: 0.08, autoPage: false, objectName: "tabla",
    rowH: Array(filas.length).fill(Math.min(0.8, 4.8 / filas.length)) });
  if (d.nota) T(s, d.nota, { x: MX, y: 6.45, w: W - 2 * MX, h: 0.4, fontSize: 13, italic: true, color: C.accent5 });
};

B.proceso = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const n = d.pasos.length, ancho = W - 2 * MX, paso = ancho / n, r = 0.42;
  const ylin = 2.35;
  s.addShape("line", { x: MX + paso / 2, y: ylin, w: ancho - paso, h: 0, line: { color: C.accent2, width: 3 }, objectName: "proceso-linea" });
  d.pasos.forEach((p, i) => {
    const cx = MX + paso * i + paso / 2;
    s.addShape("ellipse", { x: cx - r, y: ylin - r, w: 2 * r, h: 2 * r, fill: { color: i === n - 1 && d.destacarUltimo ? C.accent2 : C.text2 }, line: { color: C.background1, width: 3 }, objectName: `paso-${i}` });
    T(s, String(i + 1), { x: cx - r, y: ylin - r, w: 2 * r, h: 2 * r, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, p.t, { x: cx - paso / 2 + 0.08, y: ylin + 0.6, w: paso - 0.16, h: 0.85, fontSize: n > 5 ? 15 : 17, bold: true, color: C.text2, align: "center", valign: "top" });
    if (p.d) T(s, p.d, { x: cx - paso / 2 + 0.1, y: ylin + 1.25, w: paso - 0.2, h: 2.4, fontSize: n > 5 ? 15 : 17, color: C.text1, align: "center" });
  });
  if (d.nota) {
    s.addShape("roundRect", { x: MX, y: 6.0, w: W - 2 * MX, h: 0.75, fill: { color: C.accent6 }, line: { type: "none" }, rectRadius: 0.08, objectName: "proceso-nota" });
    T(s, d.nota, { x: MX + 0.3, y: 6.0, w: W - 2 * MX - 0.6, h: 0.75, fontSize: 15, color: C.text1, valign: "middle" });
  }
};

B.comparar = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const lados = [d.izq, d.der], cw = (W - 2 * MX - 0.9) / 2;
  const colores = [d.izq.color || C.accent5, d.der.color || C.text2];
  for (let i = 0; i < 2; i++) {
    const x = MX + i * (cw + 0.9), L = lados[i];
    s.addShape("roundRect", { x, y: 1.55, w: cw, h: 0.8, fill: { color: colores[i] }, line: { type: "none" }, rectRadius: 0.1, objectName: `comparar-encabezado-${i}` });
    s.addImage({ data: await icono(L.icono || "FaCheck", "FFFFFF"), x: x + 0.25, y: 1.72, w: 0.46, h: 0.46, altText: L.t, objectName: `comparar-icono-${i}` });
    T(s, L.t, { x: x + 0.9, y: 1.55, w: cw - 1.1, h: 0.8, fontSize: 21, bold: true, color: C.background1, valign: "middle" });
    const hb = Math.min(4.2, 0.6 + Math.max(d.izq.items.length, d.der.items.length) * 0.75);
    s.addShape("roundRect", { x, y: 2.5, w: cw, h: hb, fill: { color: i ? C.background2 : C.accent6 }, line: { type: "none" }, rectRadius: 0.1, objectName: `comparar-cuerpo-${i}` });
    T(s, L.items.map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < L.items.length - 1 } })),
      { x: x + 0.3, y: 2.75, w: cw - 0.6, h: hb - 0.4, fontSize: 18, color: C.text1, paraSpaceAfter: 10 });
  }
  const yv = 2.5 + Math.min(4.2, 0.6 + Math.max(d.izq.items.length, d.der.items.length) * 0.75) / 2 - 0.38;
  s.addShape("ellipse", { x: W / 2 - 0.38, y: yv, w: 0.76, h: 0.76, fill: { color: C.accent2 }, line: { color: C.background1, width: 3 }, objectName: "comparar-vs" });
  T(s, d.centro || "vs", { x: W / 2 - 0.38, y: yv, w: 0.76, h: 0.76, fontSize: d.centro ? 24 : 15, bold: true, color: C.background1, align: "center", valign: "middle" });
};

B.matriz = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const x0 = MX + 0.75, y0 = 1.5, cw = 3.55, ch = 2.45, g = 0.12;
  const col = [C.background2, C.text2, C.accent6, C.accent2];
  const txt = [C.text2, C.background1, C.text2, C.background1];
  d.cuadrantes.forEach((q, i) => {
    const x = x0 + (i % 2) * (cw + g), y = y0 + Math.floor(i / 2) * (ch + g);
    s.addShape("roundRect", { x, y, w: cw, h: ch, fill: { color: col[i] }, line: { type: "none" }, rectRadius: 0.08, objectName: `cuadrante-${i}` });
    const dy = i >= 2 && d.centro ? 0.55 : 0;
    T(s, q.t, { x: x + 0.2, y: y + 0.2 + dy, w: cw - 0.4, h: 0.55, fontSize: 19, bold: true, color: txt[i] });
    T(s, q.d, { x: x + 0.2, y: y + 0.8 + dy, w: cw - 0.4, h: ch - 1.0 - dy, fontSize: 15, color: txt[i] });
  });
  if (d.centro) {
    const cx = x0 + cw + g / 2, cy = y0 + ch + g / 2;
    s.addShape("roundRect", { x: cx - 1.25, y: cy - 0.35, w: 2.5, h: 0.7, fill: { color: C.accent3 }, line: { color: C.background1, width: 3 }, rectRadius: 0.1, objectName: "cuadrante-centro" });
    T(s, d.centro, { x: cx - 1.2, y: cy - 0.35, w: 2.4, h: 0.7, fontSize: 13, bold: true, color: C.background1, align: "center", valign: "middle" });
  }
  // ejes
  s.addShape("line", { x: x0 - 0.25, y: y0 + 2 * ch + g + 0.15, w: 2 * cw + g + 0.25, h: 0, line: { color: C.accent5, width: 1.5, endArrowType: "triangle" }, objectName: "eje-x" });
  s.addShape("line", { x: x0 - 0.25, y: y0, w: 0, h: 2 * ch + g + 0.15, line: { color: C.accent5, width: 1.5, beginArrowType: "triangle" }, objectName: "eje-y" });
  T(s, d.ejeX, { x: x0, y: y0 + 2 * ch + g + 0.22, w: 2 * cw + g, h: 0.35, fontSize: 13, color: C.accent5, align: "center" });
  T(s, d.ejeY, { x: MX - 0.55, y: y0 + ch - 0.2, w: 2.6, h: 0.4, fontSize: 13, color: C.accent5, align: "center", rotate: 270 });
  // panel lateral
  const px = x0 + 2 * cw + g + 0.45, pw = W - MX - px;
  s.addShape("roundRect", { x: px, y: y0, w: pw, h: 2 * ch + g, fill: { color: C.accent6 }, line: { type: "none" }, rectRadius: 0.1, objectName: "matriz-panel" });
  T(s, d.panelTitulo || "Clave", { x: px + 0.3, y: y0 + 0.25, w: pw - 0.6, h: 0.45, fontSize: 17, bold: true, color: C.text2 });
  T(s, d.panel.map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < d.panel.length - 1 } })),
    { x: px + 0.3, y: y0 + 0.8, w: pw - 0.6, h: 2 * ch + g - 1.0, fontSize: 15, color: C.text1, paraSpaceAfter: 8 });
};

B.piramide = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const n = d.niveles.length, base = 6.4, top = 1.5, hh = (base - top) / n, maxw = 6.6, cx = MX + maxw / 2;
  const cols = [C.text2, C.text2, C.accent2, C.accent2, C.accent3];
  d.niveles.forEach((nv, i) => { // i=0 base
    const y = base - (i + 1) * hh, w = maxw * (1 - i / (n + 0.6));
    s.addShape("trapezoid", { x: cx - w / 2, y: y + 0.05, w, h: hh - 0.1, fill: { color: cols[i % 5], transparency: i % 2 ? 15 : 0 }, line: { type: "none" }, objectName: `nivel-${i}` });
    T(s, nv.t, { x: cx - w / 2, y: y + 0.05, w, h: hh - 0.1, fontSize: 16, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, nv.d, { x: MX + maxw + 0.4, y: y + 0.05, w: W - MX - (MX + maxw + 0.4), h: hh - 0.1, fontSize: 15, color: C.text1, valign: "middle" });
  });
};

B.caso = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  s.addShape("roundRect", { x: MX, y: 1.5, w: 7.3, h: 5.2, fill: { color: "E6F2F1" }, line: { type: "none" }, rectRadius: 0.1, objectName: "caso-tarjeta" });
  s.addImage({ data: await icono(d.icono || "FaStethoscope", HEX.accent3), x: MX + 0.35, y: 1.75, w: 0.5, h: 0.5, altText: "Caso", objectName: "caso-icono" });
  T(s, d.etiqueta || "En la clínica", { x: MX + 1.0, y: 1.75, w: 5.8, h: 0.5, fontSize: 17, bold: true, color: C.accent3, valign: "middle" });
  T(s, d.texto, { x: MX + 0.35, y: 2.45, w: 6.6, h: 4.05, fontSize: d.texto.length < 260 ? 23 : 20, color: C.text1 });
  T(s, "Para discutir", { x: 8.3, y: 1.55, w: 4.4, h: 0.45, fontSize: 18, bold: true, color: C.text2 });
  d.preguntas.forEach((p, i) => {
    const y = 2.15 + i * (4.5 / d.preguntas.length);
    s.addShape("ellipse", { x: 8.3, y, w: 0.45, h: 0.45, fill: { color: C.accent2 }, line: { type: "none" }, objectName: `caso-num-${i}` });
    T(s, String(i + 1), { x: 8.3, y, w: 0.45, h: 0.45, fontSize: 14, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, p, { x: 8.9, y: y - 0.05, w: 3.85, h: 4.5 / d.preguntas.length - 0.1, fontSize: 17, color: C.text1 });
  });
};

B.actividad = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  s.addShape("roundRect", { x: MX, y: 1.5, w: 3.4, h: 5.2, fill: { color: C.accent4 }, line: { type: "none" }, rectRadius: 0.1, objectName: "actividad-resumen" });
  s.addImage({ data: await icono("FaClock", "FFFFFF"), x: MX + 1.3, y: 1.85, w: 0.8, h: 0.8, altText: "Duración", objectName: "actividad-reloj" });
  T(s, d.duracion, { x: MX, y: 2.8, w: 3.4, h: 1.0, fontSize: 44, bold: true, color: C.background1, align: "center", valign: "middle", fontFace: THEME.headFontFace });
  T(s, d.modalidad, { x: MX + 0.3, y: 3.9, w: 2.8, h: 2.5, fontSize: 16, color: C.background1, align: "center" });
  const n = d.pasos.length, hh = 5.2 / n;
  d.pasos.forEach((p, i) => {
    const y = 1.5 + i * hh;
    s.addShape("roundRect", { x: 4.35, y: y + 0.05, w: W - MX - 4.35, h: hh - 0.15, fill: { color: i % 2 ? C.background1 : "FBEFE3" }, line: { color: "F1D9C2", width: 1 }, rectRadius: 0.08, objectName: `actividad-paso-${i}` });
    T(s, p.t, { x: 4.6, y: y + 0.05, w: 2.4, h: hh - 0.15, fontSize: 16, bold: true, color: C.accent4, valign: "middle" });
    T(s, p.d, { x: 7.05, y: y + 0.05, w: W - MX - 7.3, h: hh - 0.15, fontSize: 17, color: C.text1, valign: "middle" });
  });
};

B.arbol = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const caja = (t, x, y, w, final) => {
    s.addShape("roundRect", { x, y, w, h: 0.75, fill: { color: final ? C.text2 : C.accent6 }, line: final ? { type: "none" } : { color: C.accent2, width: 1.25 }, rectRadius: 0.08, objectName: "arbol-" + t });
    T(s, t, { x: x + 0.05, y, w: w - 0.1, h: 0.75, fontSize: 15, bold: true, color: final ? C.background1 : C.text2, align: "center", valign: "middle" });
  };
  const une = (x1, y1, x2, y2, t) => {
    s.addShape("line", { x: Math.min(x1, x2), y: y1, w: Math.max(Math.abs(x2 - x1), 0.01), h: y2 - y1, flipH: x2 < x1, line: { color: C.accent5, width: 1.5, endArrowType: "triangle" }, objectName: "arbol-linea" });
    const w = 0.25 + t.length * 0.1;
    s.addText(t, { isTextBox: true, margin: 0, x: (x1 + x2) / 2 - w / 2, y: (y1 + y2) / 2 - 0.15, w, h: 0.3, fontSize: 13, italic: true, color: C.accent5, align: "center", valign: "middle", fill: { color: C.background1 }, objectName: "arbol-etiqueta" });
  };
  une(6.67, 2.2, 3.1, 2.95, "sí"); une(6.67, 2.2, 9.2, 2.95, "no");
  une(3.1, 3.7, 1.75, 4.45, "sí"); une(3.1, 3.7, 4.45, 4.45, "no");
  une(9.2, 3.7, 7.2, 4.45, "no"); une(9.2, 3.7, 10.2, 4.45, "sí");
  une(10.2, 5.2, 7.2, 5.95, "exposición"); une(10.2, 5.2, 9.55, 5.95, "desenlace"); une(10.2, 5.2, 11.75, 5.95, "ambos");
  caja("¿Asignas la intervención?", 5.17, 1.45, 3.0); caja("¿La asignas al azar?", 1.75, 2.95, 2.7); caja("¿Comparas grupos?", 7.85, 2.95, 2.7);
  caja("Ensayo clínico aleatorizado", 0.6, 4.45, 2.3, 1); caja("Cuasi-experimento", 3.35, 4.45, 2.2, 1); caja("Descriptivo", 6.2, 4.45, 2.0, 1);
  caja("¿De dónde partes?", 9.0, 4.45, 2.4); caja("Cohorte", 6.2, 5.95, 2.0, 1); caja("Casos y controles", 8.45, 5.95, 2.2, 1); caja("Transversal analítico", 10.9, 5.95, 1.8, 1);
};

B.frase = async ({ s, C, d }) => {
  s.addText(d.etiqueta || "Para recordar", { placeholder: "title" });
  s.addImage({ data: await icono(d.icono || "FaLightbulb", HEX.accent2), x: MX + 0.4, y: 2.2, w: 1.0, h: 1.0, altText: "Idea clave", objectName: "frase-icono" });
  T(s, d.texto, { x: MX + 1.8, y: 2.0, w: 9.9, h: 3.2, fontSize: 30, color: C.background1, fontFace: THEME.headFontFace, valign: "middle" });
  if (d.pie) T(s, d.pie, { x: MX + 1.8, y: 5.4, w: 9.9, h: 0.8, fontSize: 17, color: C.accent2 });
};

B.grafica = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const opts = {
    x: MX, y: 1.5, w: 7.4, h: 5.1, chartColors: [HEX.dk2, HEX.accent2, HEX.accent3, HEX.accent4, HEX.accent5],
    showValue: true, dataLabelColor: d.grafico === "doughnut" ? "FFFFFF" : HEX.dk1, dataLabelFontSize: 14, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: HEX.accent5, valAxisLabelColor: HEX.accent5, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
    catAxisLabelFontSize: 13, valAxisLabelFontSize: 12, legendFontFace: "+mn-lt", legendFontSize: 13,
    valGridLine: { color: "E6E6E6", size: 0.75 }, catGridLine: { style: "none" },
    showLegend: d.grafico === "doughnut", legendPos: "r", showTitle: false, objectName: "grafica",
  };
  if (d.grafico === "doughnut") { opts.holeSize = 55; opts.dataLabelFormatCode = d.formato || "0"; }
  else { opts.barDir = "bar"; opts.valAxisMinVal = 0; opts.dataLabelPosition = "outEnd"; opts.showLegend = false; opts.dataLabelFormatCode = d.formato || "0.0"; }
  if (d.columnas) { opts.barDir = "col"; opts.barGapWidthPct = d.hueco === undefined ? 60 : d.hueco; }
  if (d.series) { opts.showLegend = true; opts.legendPos = "b"; }
  if (d.sinValores) opts.showValue = false;
  if (d.ejeX) { opts.showCatAxisTitle = true; opts.catAxisTitle = d.ejeX; opts.catAxisTitleFontSize = 14; opts.catAxisTitleColor = HEX.accent5; opts.catAxisTitleFontFace = "+mn-lt"; }
  if (d.ejeY) { opts.showValAxisTitle = true; opts.valAxisTitle = d.ejeY; opts.valAxisTitleFontSize = 14; opts.valAxisTitleColor = HEX.accent5; opts.valAxisTitleFontFace = "+mn-lt"; }
  const datos = d.series ? d.series.map((x) => ({ name: x.n, labels: d.etiquetas, values: x.v })) : [{ name: d.serie, labels: d.etiquetas, values: d.valores }];
  if (!d.series && d.grafico !== "doughnut") opts.chartColors = d.etiquetas.map((_, i) => d.unColor ? HEX.dk2 : [HEX.dk2, HEX.accent2, HEX.accent3, HEX.accent4, HEX.accent5][i % 5]);
  s.addChart(d.grafico === "doughnut" ? "doughnut" : "bar", datos, opts);
  s.addShape("roundRect", { x: 8.4, y: 1.5, w: W - MX - 8.4, h: 5.1, fill: { color: C.background2 }, line: { type: "none" }, rectRadius: 0.1, objectName: "grafica-panel" });
  T(s, d.panelTitulo, { x: 8.7, y: 1.75, w: W - MX - 9.0, h: 0.5, fontSize: 18, bold: true, color: C.text2 });
  T(s, d.panel.map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < d.panel.length - 1 } })),
    { x: 8.7, y: 2.35, w: W - MX - 9.0, h: 4.0, fontSize: 17, color: C.text1, paraSpaceAfter: 8 });
};

// texto con _{sub} y ^{super}
const marcas = (t, o) => t.split(/([_^]\{[^}]*\})/).filter(Boolean).map((p) => {
  const m = p.match(/^([_^])\{(.*)\}$/);
  return { text: m ? m[2] : p, options: Object.assign({}, o, m ? (m[1] === "_" ? { subscript: true } : { superscript: true }) : {}) };
});

B.formula = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  s.addShape("roundRect", { x: MX, y: 1.55, w: 7.3, h: 2.35, fill: { color: C.background2 }, line: { type: "none" }, rectRadius: 0.1, objectName: "formula-tarjeta" });
  const f = { fontFace: THEME.headFontFace, fontSize: d.tam || 32, color: C.text2, align: "center", valign: "middle" };
  if (d.num) {
    const wl = d.wl || 1.6, xf = MX + 0.3 + wl, wf = 7.3 - 0.6 - wl;
    T(s, marcas(d.lhs + " =", {}), Object.assign({}, f, { x: MX + 0.3, y: 1.55, w: wl, h: 2.35, align: "right" }));
    T(s, marcas(d.num, {}), Object.assign({}, f, { x: xf + 0.2, y: 1.8, w: wf - 0.2, h: 0.85 }));
    s.addShape("line", { x: xf + 0.4, y: 2.73, w: wf - 0.6, h: 0, line: { color: C.text2, width: 2 }, objectName: "formula-fraccion" });
    T(s, marcas(d.den, {}), Object.assign({}, f, { x: xf + 0.2, y: 2.8, w: wf - 0.2, h: 0.85 }));
  } else T(s, marcas(d.lhs, {}), Object.assign({}, f, { x: MX + 0.2, y: 1.55, w: 6.9, h: 2.35 }));
  s.addShape("roundRect", { x: MX, y: 4.15, w: 7.3, h: 2.55, fill: { color: "E6F2F1" }, line: { type: "none" }, rectRadius: 0.1, objectName: "formula-ejemplo" });
  T(s, d.ejemploTitulo || "Con nuestros datos", { x: MX + 0.35, y: 4.3, w: 6.6, h: 0.4, fontSize: 17, bold: true, color: C.accent3 });
  T(s, marcas(d.ejemplo, {}), { x: MX + 0.35, y: 4.75, w: 6.6, h: 0.9, fontSize: 19, color: C.text1, valign: "middle" });
  T(s, marcas(d.resultado, {}), { x: MX + 0.35, y: 5.7, w: 6.6, h: 0.85, fontSize: 26, bold: true, color: C.text2, fontFace: THEME.headFontFace, valign: "middle" });
  T(s, d.dondeTitulo || "Qué es cada letra", { x: 8.3, y: 1.6, w: 4.4, h: 0.45, fontSize: 18, bold: true, color: C.text2 });
  const hh = Math.min(1.15, 4.6 / d.donde.length);
  d.donde.forEach(([k, t], i) => {
    const y = 2.15 + i * hh;
    s.addShape("roundRect", { x: 8.3, y: y + 0.05, w: 1.05, h: Math.min(0.65, hh - 0.1), fill: { color: i % 2 ? C.accent2 : C.text2 }, line: { type: "none" }, rectRadius: 0.1, objectName: `formula-letra-${i}` });
    T(s, marcas(k, {}), { x: 8.3, y: y + 0.05, w: 1.05, h: Math.min(0.65, hh - 0.1), fontSize: 18, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, t, { x: 9.5, y: y + 0.02, w: 3.25, h: hh - 0.05, fontSize: 16, color: C.text1, valign: "top" });
  });
};

// cajas [id, texto, x, y, w, h, color] y flechas [de, a, etiqueta]
B.diagrama = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const pal = { guinda: C.text2, dorado: C.accent2, verde: C.accent3, ambar: C.accent4, gris: C.accent5, rosa: C.background2, crema: C.accent6 };
  const caj = {};
  d.cajas.forEach((c) => (caj[c[0]] = c));
  (d.flechas || []).forEach(([a, b], i) => {
    const A = caj[a], D = caj[b], ca = [A[2] + A[4] / 2, A[3] + A[5] / 2], cb = [D[2] + D[4] / 2, D[3] + D[5] / 2];
    const borde = (Q, c, o) => { const dx = o[0] - c[0], dy = o[1] - c[1], t = Math.min(dx ? Q[4] / 2 / Math.abs(dx) : 9, dy ? Q[5] / 2 / Math.abs(dy) : 9); return [c[0] + dx * t, c[1] + dy * t]; };
    const p = borde(A, ca, cb), q = borde(D, cb, ca);
    s.addShape("line", { x: Math.min(p[0], q[0]), y: Math.min(p[1], q[1]), w: Math.abs(q[0] - p[0]), h: Math.abs(q[1] - p[1]), flipH: q[0] < p[0] - 0.001, flipV: q[1] < p[1] - 0.001, line: { color: C.accent5, width: 2.25, endArrowType: "triangle" }, objectName: `flecha-${i}` });
  });
  d.cajas.forEach(([id, t, x, y, w, h, col]) => {
    const claro = col === "rosa" || col === "crema";
    s.addShape("roundRect", { x, y, w, h, fill: { color: pal[col || "guinda"] }, line: { type: "none" }, rectRadius: 0.1, objectName: "caja-" + id });
    const [a, ...r] = t.split("\n");
    T(s, [{ text: a, options: { bold: true, fontSize: 18, breakLine: r.length > 0 } }].concat(r.length ? [{ text: r.join(" "), options: { fontSize: 15 } }] : []),
      { x: x + 0.1, y, w: w - 0.2, h, color: claro ? C.text2 : C.background1, align: "center", valign: "middle" });
  });
  if (d.nota) {
    s.addShape("roundRect", { x: MX, y: 6.0, w: W - 2 * MX, h: 0.75, fill: { color: C.accent6 }, line: { type: "none" }, rectRadius: 0.08, objectName: "diagrama-nota" });
    T(s, d.nota, { x: MX + 0.3, y: 6.0, w: W - 2 * MX - 0.6, h: 0.75, fontSize: 17, color: C.text1, valign: "middle" });
  }
};

B.gantt = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const x0 = 4.1, anc = W - MX - x0, m = anc / d.meses.length, y0 = 2.0, hh = 4.3 / d.tareas.length;
  const pal = { guinda: C.text2, dorado: C.accent2, verde: C.accent3, ambar: C.accent4 };
  d.meses.forEach((t, i) => T(s, t, { x: x0 + i * m, y: 1.5, w: m, h: 0.4, fontSize: 15, bold: true, color: C.accent5, align: "center", valign: "middle" }));
  d.tareas.forEach(([t, a, b, col], i) => {
    const y = y0 + i * hh;
    T(s, t, { x: MX, y, w: x0 - MX - 0.2, h: hh, fontSize: 17, color: C.text1, valign: "middle" });
    s.addShape("rect", { x: x0, y: y + 0.07, w: anc, h: hh - 0.14, fill: { color: C.background2 }, line: { type: "none" }, objectName: `gantt-fondo-${i}` });
    s.addShape("roundRect", { x: x0 + a * m, y: y + 0.07, w: (b - a) * m, h: hh - 0.14, fill: { color: pal[col] }, line: { type: "none" }, rectRadius: 0.06, objectName: `gantt-barra-${i}` });
  });
  if (d.nota) T(s, d.nota, { x: MX, y: 6.42, w: W - 2 * MX, h: 0.45, fontSize: 16, italic: true, color: C.accent5, valign: "middle" });
};

B.diana = async ({ s, C, d }) => {
  s.addText(d.titulo, { placeholder: "title" });
  const an = (W - 2 * MX) / 3;
  d.dianas.forEach((q, i) => {
    const cx = MX + an * i + an / 2, cy = 3.2;
    [[1.6, C.background2], [1.12, C.background1], [0.66, C.accent2], [0.24, C.background1]].forEach(([r, col], j) =>
      s.addShape("ellipse", { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r, fill: { color: col }, line: { type: "none" }, objectName: `diana-${i}-${j}` }));
    q.p.forEach(([a, b], j) => s.addShape("ellipse", { x: cx + a - 0.1, y: cy - b - 0.1, w: 0.2, h: 0.2, fill: { color: C.text2 }, line: { color: C.background1, width: 0.75 }, objectName: `tiro-${i}-${j}` }));
    T(s, q.t, { x: cx - an / 2 + 0.15, y: 5.0, w: an - 0.3, h: 0.5, fontSize: 19, bold: true, color: C.text2, align: "center", valign: "middle" });
    T(s, q.d, { x: cx - an / 2 + 0.25, y: 5.5, w: an - 0.5, h: 1.0, fontSize: 17, color: C.text1, align: "center" });
  });
  T(s, d.nota || "", { x: MX, y: 6.5, w: W - 2 * MX, h: 0.35, fontSize: 13, italic: true, color: C.accent5 });
};

B.cierre = async ({ s, C, d }) => {
  s.addText(d.titulo || "Lo que nos llevamos", { placeholder: "title" });
  const n = d.ideas.length, cw = (W - 2 * MX - 0.8 - 0.3 * (n - 1)) / n;
  d.ideas.forEach((t, i) => {
    const x = MX + 0.4 + i * (cw + 0.3);
    s.addShape("roundRect", { x, y: 2.0, w: cw, h: 3.0, fill: { color: C.background1, transparency: 88 }, line: { color: C.accent2, width: 1 }, rectRadius: 0.1, objectName: `cierre-idea-${i}` });
    T(s, String(i + 1).padStart(2, "0"), { x: x + 0.3, y: 2.2, w: 1.5, h: 0.7, fontSize: 32, bold: true, color: C.accent2, fontFace: THEME.headFontFace });
    T(s, t, { x: x + 0.3, y: 3.0, w: cw - 0.6, h: 1.9, fontSize: 17, color: C.background1 });
  });
  if (d.proxima) {
    s.addImage({ data: await icono("FaArrowRight", HEX.accent2), x: MX + 0.4, y: 5.65, w: 0.4, h: 0.4, altText: "Próxima clase", objectName: "cierre-flecha" });
    T(s, d.proxima, { x: MX + 1.0, y: 5.5, w: 11, h: 0.7, fontSize: 17, color: C.background1, valign: "middle" });
  }
};

// ---------- construcción ----------
async function construir(num) {
  const cap = require(`./contenido/cap${String(num).padStart(2, "0")}.js`);
  // espacio duro para que no se separen las cifras de su símbolo ni los millares
  const pega = (v) => typeof v === "string" ? v.replace(/(\d) %/g, "$1\u00A0%").replace(/(\d) (?=000\b)/g, "$1\u00A0")
    : Array.isArray(v) ? v.map(pega) : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, k === "formato" ? x : pega(x)])) : v;
  cap.diapositivas = pega(cap.diapositivas);
  const { pres, C } = nuevaPresentacion(cap);
  let seccion = null;
  for (const d of cap.diapositivas) {
    if (d.seccion && d.seccion !== seccion) { seccion = d.seccion; pres.addSection({ title: seccion }); }
    if (!seccion) { seccion = "Apertura"; pres.addSection({ title: seccion }); }
    const layout = d.tipo === "portada" ? "PORTADA" : ["frase", "cierre"].includes(d.tipo) ? "OSCURA" : "CONTENIDO";
    const s = pres.addSlide({ masterName: layout, sectionTitle: seccion });
    await B[d.tipo]({ s, C, d, cap });
    if (d.notas) s.addNotes(d.notas);
  }
  const salida = path.join(__dirname, `Cap${String(num).padStart(2, "0")}_${cap.archivo}.pptx`);
  await pres.writeFile({ fileName: salida });
  await applyTheme(salida, THEME);
  console.log("ok", path.basename(salida), cap.diapositivas.length, "diapositivas");
}

(async () => {
  const args = process.argv.slice(2).map(Number);
  const caps = args.length ? args : fs.readdirSync(path.join(__dirname, "contenido")).filter((f) => /^cap\d+\.js$/.test(f)).map((f) => +f.slice(3, 5)).sort((a, b) => a - b);
  for (const c of caps) await construir(c);
})().catch((e) => { console.error(e); process.exit(1); });
