Plantillas de diseño de Digital ImPad para LinkedIn (estilo azul neón).
- render_fotos.py: genera imágenes 1200x1200 con Playwright + Chrome (dict P, una entrada por post). Fuente Poppins.
- render_videos.py: anima esos diseños y graba MP4 1080x1080 de 12 s (necesita ffmpeg). Importa render_fotos.py.
Archivos publicados: linkedin/li-NN.jpg (fotos) y linkedin/li-NN.mp4 (videos). URL pública:
https://raw.githubusercontent.com/avariascuentas/digitalimpad-media/main/linkedin/<archivo>
- ig_reel_voz.py: Reel de Instagram 1080x1920 (16 s, H.264 + AAC silencioso), fotograma a fotograma. Base para reels IG.
Instagram: instagram/ig-NN.(jpg|mp4), registro en instagram/LOG.md.
- ig_reel_citas.py: Reel IG 1080x1920 (17 s) con demo de chat de WhatsApp animada (agente de citas). Uso: python3 tools/ig_reel_citas.py instagram/ig-NN.mp4
- ig_carrusel_farmacia.py: carrusel IG 1080x1350 (6 slides) farmacias + agente de atención, con helper chat(). Uso: python3 tools/ig_carrusel_farmacia.py instagram/ig-NN
- ig_imagen_medida.py: imagen IG 1080x1350 (estudios profesionales + agente a medida, mockup WhatsApp). Uso: python3 tools/ig_imagen_medida.py instagram/ig-NN.jpg
- ig_reel_ventas.py: Reel IG 1080x1920 (17 s) demo WhatsApp agente de ventas (gimnasios, Año Nuevo). Uso: python3 tools/ig_reel_ventas.py instagram/ig-NN.mp4 [prefijo_previews]
