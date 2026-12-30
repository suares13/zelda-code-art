from PIL import Image, ImageEnhance
import json

IMAGEM = "zelda.jpg"
LARGURA_TOTAL = 260     # Mais colunas para preencher melhor a tela
ALTURA_LINHAS = 82      # Mais linhas = rosto mais nítido
PROPORCAO_FONTE = 0.46

# 1. Abre e aumenta brilho, contraste e saturação
img = Image.open(IMAGEM).convert("RGB")
img = ImageEnhance.Contrast(img).enhance(1.25)
img = ImageEnhance.Color(img).enhance(1.35)
img = ImageEnhance.Brightness(img).enhance(1.45)

# 2. Redimensiona sem distorcer o rosto
razao = img.width / img.height
largura_img = min(int((ALTURA_LINHAS / PROPORCAO_FONTE) * razao), LARGURA_TOTAL)
img_redim = img.resize((largura_img, ALTURA_LINHAS), Image.Resampling.LANCZOS)

# 3. Centraliza na tela
cor_fundo = img_redim.getpixel((0, 0))
canvas = Image.new("RGB", (LARGURA_TOTAL, ALTURA_LINHAS), cor_fundo)
offset_x = (LARGURA_TOTAL - largura_img) // 2
canvas.paste(img_redim, (offset_x, 0))

# 4. Reduz para 128 cores
canvas = canvas.quantize(colors=128).convert("RGB")

# 5. Salva o mapa de cores mantendo o código do fundo levemente visível
grid = []
for y in range(ALTURA_LINHAS):
    linha_cores = []
    for x in range(LARGURA_TOTAL):
        r, g, b = canvas.getpixel((x, y))
        r, g, b = max(r, 42), max(g, 42), max(b, 48)
        linha_cores.append(f"#{r:02x}{g:02x}{b:02x}")
    grid.append(linha_cores)

with open("zelda_map.json", "w", encoding="utf-8") as f:
    json.dump({"width": LARGURA_TOTAL, "height": ALTURA_LINHAS, "grid": grid}, f)

# 6. Gera o arquivo de código JS denso
BASE_CODE = """const HYRULE = { realm: "Hyrule", relic: "Triforce", keeper: "Zelda", wisdom: 0x1A4F, courage: 0x2B8C, power: 0x9E01 };
const vec3 = (x = 0, y = 0, z = 0) => [x, y, z];
const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const scale = (v, k) => [v[0] * k, v[1] * k, v[2] * k];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const norm = (v) => { const l = Math.hypot(...v) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
const clamp = (x, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, x));
function triforceLight(pos, normal, eye) { const l = norm(sub([0, 4.2, -3], pos)); const diff = Math.max(0, dot(normal, l)); const h = norm(add(l, norm(sub(eye, pos)))); const spec = Math.pow(Math.max(0, dot(normal, h)), 48); return { diff, spec, glow: clamp(diff * 0.85 + spec * 0.65) }; }
function ocarinaWave(freq, t, decay = 0.92) { return Math.sin(2 * Math.PI * freq * t) * Math.exp(-t * (1 - decay)); }
function templeOfTime(hour, sealActive = true) { const notes = [440, 523.25, 659.25, 587.33, 493.88]; return notes.map((f, i) => ({ step: i, wave: ocarinaWave(f, hour * 0.1 + i * 0.05), sealed: sealActive })); }
function sageBarrier(nodes, energy) { let total = 0; for (let i = 0; i < nodes.length; i++) { const p = nodes[i]; total += Math.hypot(p[0], p[1], p[2]) * energy; } return { stable: total > 12.5, flux: Number(total.toFixed(4)) }; }
function royalCrest(u, v) { const ax = Math.abs(u); const top = v > 0 && ax < (1 - v) * 0.5; const left = v <= 0 && u < 0 && Math.abs(u + 0.5) < (1 + v) * 0.5; const right = v <= 0 && u >= 0 && Math.abs(u - 0.5) < (1 + v) * 0.5; return top || left || right; }
function renderSanctuary(w, h) { const frame = []; for (let y = 0; y < h; y++) { for (let x = 0; x < w; x++) { const u = (x / w) * 2 - 1, v = 1 - (y / h) * 2; frame.push(royalCrest(u, v) ? 1 : 0); } } return frame; }"""

tokens = BASE_CODE.split()
linhas_codigo = []
idx = 0
for _ in range(ALTURA_LINHAS):
    linha = ""
    while len(linha) < LARGURA_TOTAL:
        palavra = tokens[idx % len(tokens)]
        linha = f"{linha} {palavra}" if linha else palavra
        idx += 1
    linhas_codigo.append(linha)

with open("zelda_code.js", "w", encoding="utf-8") as f:
    f.write("\n".join(linhas_codigo))

print("Pronto! Mapa atualizado.")