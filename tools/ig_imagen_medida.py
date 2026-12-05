"""Imagen IG 1080x1350 (estilo azul neón). Estudios profesionales / agente a medida. Uso: python3 tools/ig_imagen_medida.py <salida.jpg>
Reutiliza BASE/FOOT de ig_carrusel_farmacia.py (copiados) con mockup de WhatsApp."""
import asyncio, sys
from playwright.async_api import async_playwright
sys.argv_out=sys.argv[1]
src=open(__file__.replace('ig_imagen_medida.py','ig_carrusel_farmacia.py')).read()
BASE_START=src.index('BASE=f"""'); BASE_END=src.index('"""\nFOOT')+3
W,H=1080,1350
exec(src[BASE_START:BASE_END])
FOOT='<div class="brand">Digital <b>ImPad</b></div><div class="url">digitalimpad.com</div>'
msgs=[('in','Hola, soy Marta Gómez. ¿Cómo va lo de mi declaración?','21:37'),
 ('out','¡Hola, Marta! 👋 Ya tenemos tus facturas. Solo falta el <b>certificado de retenciones</b>. ¿Me lo envías por aquí? 📎','21:37'),
 ('in','📄 certificado_retenciones.pdf','21:39'),
 ('out','¡Recibido! ✅ Ya está en tu ficha y avisé a tu asesora.','21:39')]
bub=''.join(f'<div class="b {k}">{t}<div class="t">{h2}{" ✓✓" if k=="in" else ""}</div></div>' for k,t,h2 in msgs)
HTML=f'''<div style="position:absolute;left:70px;top:80px;right:70px"><span class="tag">💼 Estudios profesionales</span>
<h1 style="font-size:70px;margin-top:34px">“¿Cómo va<br>mi trámite?” <span style="font-size:56px">🗂️</span></h1>
<p style="font-size:32px;line-height:1.35;color:#c9d0ff;margin-top:18px">Cierre de año: la pregunta que más se repite.<br><b style="color:#fff">Que la responda un agente con IA a medida.</b></p></div>
<style>.b{{font-size:24px;padding:13px 18px}}</style><div class="phone" style="top:455px;width:800px"><div class="wa-top"><div class="av">EG</div><div>Estudio García &amp; Asociados<br><span style="font-size:18px;color:#7ee8ff">en línea · asistente IA</span></div></div>
<div class="wa-body" style="font-size:0;padding:20px 22px;gap:12px">{bub}</div></div>
<div style="position:absolute;left:70px;right:70px;bottom:120px;background:#0d1440ee;border:2px solid #5d74ff;border-radius:26px;padding:20px 28px;font-size:26px;line-height:1.35;box-shadow:0 0 50px #3C51D766">
🧠 Entrenado con la información de <em>tu</em> estudio y conectado a tu CRM o gestor de expedientes.</div>'''
async def main(out):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await b.new_page(viewport={"width":W,"height":H})
    await pg.set_content(f"<html><head><meta charset='utf-8'><style>{BASE}</style></head><body><div class='bg'></div>{HTML}{FOOT}</body></html>"); await pg.wait_for_timeout(500)
    await pg.screenshot(path=out,type="jpeg",quality=92); await b.close()
asyncio.run(main(sys.argv[1]))
