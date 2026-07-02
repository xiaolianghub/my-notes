const pptxgen = require("pptxgenjs");

let pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.title = '2026年AI大模型对比';
pres.author = 'AI Assistant';

const PRIMARY = "1E3A5F";
const SECONDARY = "3B82F6";
const ACCENT = "60A5FA";
const LIGHT = "F0F9FF";
const DARK = "0F172A";
const WHITE = "FFFFFF";
const GRAY = "64748B";

function makeShadow() {
  return { type: "outer", blur: 4, offset: 2, angle: 135, color: "000000", opacity: 0.1 };
}

let slide1 = pres.addSlide();
slide1.background = { color: PRIMARY };
slide1.addText("2026年AI大模型对比", {
  x: 0.5, y: 1.8, w: 9, h: 1.2,
  fontSize: 44, fontFace: "Arial", color: WHITE, bold: true, align: "left", margin: 0
});
slide1.addText("能力、价格与选型指南", {
  x: 0.5, y: 3.1, w: 9, h: 0.6,
  fontSize: 20, fontFace: "Arial", color: ACCENT, align: "left", margin: 0
});
slide1.addShape(pres.shapes.RECTANGLE, {
  x: 0.5, y: 4.2, w: 2, h: 0.06, fill: { color: ACCENT }
});

let slide2 = pres.addSlide();
slide2.background = { color: LIGHT };
slide2.addText("主要模型概览", {
  x: 0.5, y: 0.3, w: 9, h: 0.7,
  fontSize: 32, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
});

const models = [
  { name: "Google Gemini", color: SECONDARY, items: ["Gemini 3.1 Pro", "Gemini 2.5 Flash"] },
  { name: "Anthropic Claude", color: "8B5CF6", items: ["Claude Opus 4.6", "Claude Sonnet 4.6", "Claude Haiku 3.5"] },
  { name: "OpenAI GPT", color: "10B981", items: ["GPT-5.2", "GPT-5.3 Codex", "GPT-4.1系列"] },
  { name: "DeepSeek", color: "F59E0B", items: ["DeepSeek V3"] }
];

models.forEach((m, i) => {
  let x = 0.5 + (i * 2.3);
  slide2.addShape(pres.shapes.RECTANGLE, {
    x: x, y: 1.3, w: 2.1, h: 2.8, fill: { color: WHITE }, shadow: makeShadow()
  });
  slide2.addShape(pres.shapes.RECTANGLE, {
    x: x, y: 1.3, w: 2.1, h: 0.5, fill: { color: m.color }
  });
  slide2.addText(m.name, {
    x: x, y: 1.35, w: 2.1, h: 0.45,
    fontSize: 14, fontFace: "Arial", color: WHITE, bold: true, align: "center", margin: 0
  });
  slide2.addText(m.items.join("\n"), {
    x: x + 0.15, y: 1.95, w: 1.8, h: 2,
    fontSize: 12, fontFace: "Arial", color: DARK, align: "left", margin: 0
  });
});

let slide3 = pres.addSlide();
slide3.background = { color: LIGHT };
slide3.addText("能力对比 (Benchmark)", {
  x: 0.5, y: 0.3, w: 9, h: 0.7,
  fontSize: 32, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
});

slide3.addShape(pres.shapes.RECTANGLE, {
  x: 0.5, y: 1.2, w: 4.3, h: 3.8, fill: { color: WHITE }, shadow: makeShadow()
});
slide3.addText("编码能力 (SWE-bench)", {
  x: 0.7, y: 1.35, w: 4, h: 0.4,
  fontSize: 16, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
});
slide3.addText([
  { text: "Claude Opus 4.6: 80.8%", options: { breakLine: true, bold: true } },
  { text: "Claude Opus 4.5: 80.9%", options: { breakLine: true } },
  { text: "GPT-5.3 Codex: 72.1%", options: { breakLine: true } }
], { x: 0.7, y: 1.85, w: 4, h: 2.5, fontSize: 14, fontFace: "Arial", color: DARK, margin: 0 });

slide3.addShape(pres.shapes.RECTANGLE, {
  x: 5.2, y: 1.2, w: 4.3, h: 3.8, fill: { color: WHITE }, shadow: makeShadow()
});
slide3.addText("推理能力 (ARC-AGI-2)", {
  x: 5.4, y: 1.35, w: 4, h: 0.4,
  fontSize: 16, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
});
slide3.addText([
  { text: "Gemini 3.1 Pro: 77.1%", options: { breakLine: true, bold: true } },
  { text: "GPT-5.2: 52.9%", options: { breakLine: true } }
], { x: 5.4, y: 1.85, w: 4, h: 2.5, fontSize: 14, fontFace: "Arial", color: DARK, margin: 0 });

let slide4 = pres.addSlide();
slide4.background = { color: LIGHT };
slide4.addText("价格对比 (每百万tokens)", {
  x: 0.5, y: 0.3, w: 9, h: 0.7,
  fontSize: 32, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
});

slide4.addTable([
  [
    { text: "模型", options: { fill: { color: PRIMARY }, color: WHITE, bold: true } },
    { text: "输入价格", options: { fill: { color: PRIMARY }, color: WHITE, bold: true } },
    { text: "输出价格", options: { fill: { color: PRIMARY }, color: WHITE, bold: true } },
    { text: "适合场景", options: { fill: { color: PRIMARY }, color: WHITE, bold: true } }
  ],
  [{ text: "Gemini 2.5 Flash", options: { bold: true } }, "$0.15-0.30", "$0.60-3.50", "性价比之王" ],
  [{ text: "GPT-4.1 nano", options: { bold: true } }, "$0.10", "$0.40", "轻量任务" ],
  [{ text: "DeepSeek V3", options: { bold: true } }, "$0.27", "$1.10", "中文任务" ],
  [{ text: "Claude Haiku 3.5", options: { bold: true } }, "$0.80", "$4.00", "日常代码" ],
  [{ text: "Claude Sonnet 4.6", options: { bold: true } }, "$3", "$15", "长文本推理" ],
  [{ text: "Claude Opus 4.6", options: { bold: true } }, "$5", "$25", "专家级代码" ]
], {
  x: 0.5, y: 1.1, w: 9, h: 3,
  fontFace: "Arial", fontSize: 11, color: DARK,
  border: { pt: 0.5, color: "E2E8F0" },
  colW: [2.5, 2, 2, 2.5]
});

let slide5 = pres.addSlide();
slide5.background = { color: LIGHT };
slide5.addText("选型建议", {
  x: 0.5, y: 0.3, w: 9, h: 0.7,
  fontSize: 32, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
});

const scenarios = [
  { title: "编码开发", desc: "Claude Opus 4.6 / GPT-5.3 Codex", color: SECONDARY },
  { title: "科学推理", desc: "Gemini 3.1 Pro", color: SECONDARY },
  { title: "数学分析", desc: "GPT-5.2", color: SECONDARY },
  { title: "长文档分析", desc: "Gemini 3 Pro (100万上下文)", color: SECONDARY },
  { title: "多模态任务", desc: "Gemini 3 Pro", color: SECONDARY },
  { title: "成本敏感", desc: "Gemini 2.5 Flash / GPT-4.1 nano", color: SECONDARY }
];

scenarios.forEach((s, i) => {
  let row = Math.floor(i / 2);
  let col = i % 2;
  let x = 0.5 + col * 4.7;
  let y = 1.1 + row * 1.4;

  slide5.addShape(pres.shapes.RECTANGLE, {
    x: x, y: y, w: 4.5, h: 1.2, fill: { color: WHITE }, shadow: makeShadow()
  });
  slide5.addShape(pres.shapes.RECTANGLE, {
    x: x, y: y, w: 0.08, h: 1.2, fill: { color: s.color }
  });
  slide5.addText(s.title, {
    x: x + 0.2, y: y + 0.15, w: 4.1, h: 0.4,
    fontSize: 14, fontFace: "Arial", color: PRIMARY, bold: true, margin: 0
  });
  slide5.addText(s.desc, {
    x: x + 0.2, y: y + 0.55, w: 4.1, h: 0.5,
    fontSize: 12, fontFace: "Arial", color: GRAY, margin: 0
  });
});

let slide6 = pres.addSlide();
slide6.background = { color: PRIMARY };
slide6.addText("市场份额 (2026.1)", {
  x: 0.5, y: 0.5, w: 9, h: 0.7,
  fontSize: 32, fontFace: "Arial", color: WHITE, bold: true, margin: 0
});

slide6.addShape(pres.shapes.RECTANGLE, {
  x: 0.8, y: 1.5, w: 3.5, h: 2.5, fill: { color: "10B981" }, shadow: makeShadow()
});
slide6.addText("68%", {
  x: 0.8, y: 1.7, w: 3.5, h: 1,
  fontSize: 56, fontFace: "Arial", color: WHITE, bold: true, align: "center", margin: 0
});
slide6.addText("ChatGPT", {
  x: 0.8, y: 2.8, w: 3.5, h: 0.5,
  fontSize: 18, fontFace: "Arial", color: WHITE, align: "center", margin: 0
});
slide6.addText("↓19%", {
  x: 0.8, y: 3.3, w: 3.5, h: 0.4,
  fontSize: 14, fontFace: "Arial", color: "DCFCE7", align: "center", margin: 0
});

slide6.addShape(pres.shapes.RECTANGLE, {
  x: 5.3, y: 1.5, w: 3.5, h: 2.5, fill: { color: SECONDARY }, shadow: makeShadow()
});
slide6.addText("18.2%", {
  x: 5.3, y: 1.7, w: 3.5, h: 1,
  fontSize: 56, fontFace: "Arial", color: WHITE, bold: true, align: "center", margin: 0
});
slide6.addText("Google Gemini", {
  x: 5.3, y: 2.8, w: 3.5, h: 0.5,
  fontSize: 18, fontFace: "Arial", color: WHITE, align: "center", margin: 0
});
slide6.addText("↑3倍", {
  x: 5.3, y: 3.3, w: 3.5, h: 0.4,
  fontSize: 14, fontFace: "Arial", color: "DBEAFE", align: "center", margin: 0
});

slide6.addText("GPT份额下降，Gemini快速增长", {
  x: 0.5, y: 4.5, w: 9, h: 0.5,
  fontSize: 14, fontFace: "Arial", color: ACCENT, align: "center", margin: 0
});

const os = require('os');
const desktop = os.homedir() + "/Desktop";
const outFile = desktop + "/AI大模型对比2026.pptx";

pres.writeFile({ fileName: outFile })
  .then(() => console.log("✅ PPT created:", outFile))
  .catch(err => console.error("❌ Error:", err));
