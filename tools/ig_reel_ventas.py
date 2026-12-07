# Reel IG 1080x1920 (agente de ventas, gimnasios, Año Nuevo). Demo de chat de WhatsApp.
# Render fotograma a fotograma con Playwright + ffmpeg con pista AAC silenciosa.
# Uso: python3 tools/ig_reel_ventas.py salida.mp4 [prefijo_previews]
import asyncio, subprocess, sys, os, tempfile, shutil
from playwright.async_api import async_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel.mp4"
DUR, FPS = 17.0, 30
CSS = """*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Poppins,sans-serif;color:#fff;overflow:hidden;position:relative;
background:radial-gradient(circle at 85% 8%,#3C51D7bb,transparent 40%),radial-gradient(circle at 5% 70%,#00dcff33,transparent 40%),linear-gradient(170deg,#141a4d,#070a24)}
.tag{display:inline-block;font-size:30px;font-weight:700;letter-spacing:3px;text-transform:uppercase;border-radius:40px;padding:12px 30px;color:#7ee8ff;border:2px solid #7ee8ff66}
h1{font-weight:800;line-height:1.08;font-size:84px}em{font-style:normal;color:#7ee8ff}
.brand{position:absolute;left:70px;bottom:70px;font-weight:800;font-size:40px}.brand b{color:#6f84ff}
.url{position:absolute;right:70px;bottom:78px;font-size:32px;color:#aab4ff}
.phone{position:absolute;left:150px;right:150px;top:640px;height:1060px;border-radius:70px;background:#0b141a;border:14px solid #1d2340;box-shadow:0 40px 120px rgba(0,0,0,.55),0 0 90px rgba(93,116,255,.4);overflow:hidden}
.wa-top{background:#1f2c34;height:150px;display:flex;align-items:flex-end;padding:0 30px 22px;gap:20px;font-size:30px;font-weight:600}
.wa-top small{display:block;font-size:21px;color:#7ee8ff;font-weight:400}
.av{width:72px;height:72px;border-radius:50%;background:linear-gradient(135deg,#3C51D7,#7ee8ff);display:flex;align-items:center;justify-content:center;font-size:36px}
.wa-body{padding:24px 22px;display:flex;flex-direction:column}
.day{align-self:center;background:#182229;color:#9fb3bf;font-size:20px;padding:6px 16px;border-radius:8px;margin-bottom:18px}
.b{max-width:84%;padding:16px 20px;border-radius:20px;font-size:27px;line-height:1.35;margin-bottom:16px;opacity:0;animation:up .5s cubic-bezier(.2,.8,.2,1) both}
.in{background:#202c33;border-top-left-radius:4px}.out{background:#005c4b;margin-left:auto;border-top-right-radius:4px}
.t{font-size:17px;color:#9fb3bf;text-align:right;margin-top:4px}
.tp{font-size:34px;letter-spacing:6px;line-height:1;overflow:hidden;animation:tp 1.2s both}
@keyframes tp{0%{opacity:0;max-height:0;padding:0 20px;margin-bottom:0}15%,85%{opacity:1;max-height:80px;padding:14px 20px;margin-bottom:16px}100%{opacity:0;max-height:0;padding:0 20px;margin-bottom:0}}
@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
.end{position:absolute;inset:0;background:linear-gradient(170deg,#141a4d,#070a24);display:flex;flex-direction:column;justify-content:center;padding:0 80px;opacity:0;animation:fade .7s both}
@keyframes fade{from{opacity:0}to{opacity:1}}
.chip{background:#ffffff12;border:1px solid #ffffff2a;border-radius:22px;padding:20px 26px;font-size:34px;margin-top:22px;opacity:0;animation:up .6s both}
.cta{margin-top:60px;display:inline-block;background:linear-gradient(90deg,#3C51D7,#00c8ff);border-radius:60px;padding:30px 50px;font-size:46px;font-weight:800;opacity:0;animation:up .6s both;box-shadow:0 0 60px #00c8ff66}
.intro{opacity:0;animation:up .8s both}
"""
# (in/out, texto, hora, aparición en s)
MS = [("in", "¡Hola! Quiero empezar el gym en enero 🏋️ ¿Qué planes tienen?", "00:41", 2.6),
      ("out", "¡Hola y feliz año! 🎉 ¿Qué te gustaría hacer: sala de musculación, clases o las dos?", "00:41", 4.8),
      ("in", "Las dos, y si puede ser con horario de tarde", "00:42", 6.8),
      ("out", "Te recomiendo el <b>Plan Full</b>: sala + todas las clases, abierto hasta las 23. 💪 Aquí tienes el link de pago para inscribirte 👉 🔗 Pagar ahora", "00:42", 8.8),
      ("in", "¡Listo, pagado! 🙌", "00:43", 10.6)]
def bub(k, x, h, t):
    tp = f'<div class="b {k} tp" style="animation-delay:{t-1.2:.2f}s">•••</div>' if k == "out" else ""
    chk = " ✓✓" if k == "out" else ""
    return tp + f'<div class="b {k}" style="animation-delay:{t}s">{x}<div class="t">{h}{chk}</div></div>'
msgs = ''.join(bub(*m) for m in MS)
END = 12.0
HTML = f"""<div style="position:absolute;left:70px;right:70px;top:130px" class="intro">
<span class="tag">🛒 Agente de ventas · Gimnasios</span>
<h1 style="margin-top:36px">1 de enero, 00:41.<br>Alguien quiere<br><em>inscribirse al gym.</em></h1></div>
<div class="phone intro" style="animation-delay:.5s"><div class="wa-top"><div class="av">🏋️</div><div>Gym Activa<small>en línea · asistente IA</small></div></div>
<div class="wa-body"><div class="day">1 DE ENERO</div>{msgs}</div></div>
<div class="end" style="animation-delay:{END}s">
<span class="tag" style="align-self:flex-start;opacity:0;animation:up .6s {END+.2}s both">Año nuevo, ventas nuevas</span>
<div class="chip" style="animation-delay:{END+.5}s">💬 Pregunta y recomienda el plan ideal</div>
<div class="chip" style="animation-delay:{END+.8}s">🔗 Envía el link de pago</div>
<div class="chip" style="animation-delay:{END+1.1}s">✅ Cierra la venta, aunque sea 1 de enero</div>
<div style="align-self:flex-start"><div class="cta" style="animation-delay:{END+1.6}s">📩 Escríbenos por DM</div></div>
<div style="font-size:34px;color:#c9d0ff;margin-top:40px;opacity:0;animation:up .6s {END+2.0}s both">Agentes de ventas con IA para tu negocio</div>
</div>
<div class="brand">Digital <b>ImPad</b></div><div class="url">digitalimpad.com</div>"""
JS = """(t)=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});}"""
async def main():
    tmp = tempfile.mkdtemp()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{HTML}</body></html>")
        await pg.wait_for_timeout(800)
        n = int(DUR * FPS)
        for i in range(n):
            await pg.evaluate(JS, i / FPS)
            await pg.screenshot(path=f"{tmp}/f{i:04d}.jpg", type="jpeg", quality=92)
        await b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%04d.jpg",
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT], check=True)
    pre = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(OUT)[0]
    for t in (1.5, 4.0, 7.5, 11.5, 16.5):
        shutil.copy(f"{tmp}/f{int(t*FPS):04d}.jpg", pre + f"_t{t}.jpg")
    shutil.rmtree(tmp)
asyncio.run(main())
