from PIL import Image, ImageDraw, ImageFont

WIDTH = 1400
HEIGHT = 900
BACKGROUND = (250, 250, 250)
PANEL = (255, 255, 255)
BORDER = (200, 200, 200)
TEXT = (34, 34, 34)
ACCENT = (25, 118, 210)
SECONDARY = (84, 110, 122)

img = Image.new('RGB', (WIDTH, HEIGHT), BACKGROUND)
d = ImageDraw.Draw(img)

try:
    font = ImageFont.truetype('arial.ttf', 24)
    small_font = ImageFont.truetype('arial.ttf', 18)
    title_font = ImageFont.truetype('arial.ttf', 32)
except Exception:
    font = ImageFont.load_default()
    small_font = ImageFont.load_default()
    title_font = ImageFont.load_default()

margin = 40
card_w = 380
card_h = 500
space = 30
x = margin

panels = [
    ('Inicio / Dashboard', 'Resumen de tareas, botón + Crear tarea, filtros por estado y orden ICE.'),
    ('Crear tarea', 'Formulario de descripción, botón Calcular ICE, vista previa de puntuaciones.'),
    ('Confirmar ICE', 'Editar valores Impact/Confidence/Ease, ver score ICE y confirmar tarea.'),
    ('Lista de tareas', 'Task cards con estado, ordenación y acciones de completar/borrar.'),
]

for i, (title, desc) in enumerate(panels):
    row = i // 2
    col = i % 2
    x = margin + col * (card_w + space)
    y = margin + row * (card_h + space)
    d.rectangle([x, y, x + card_w, y + card_h], fill=PANEL, outline=BORDER, width=2)
    d.text((x + 20, y + 20), title, font=title_font, fill=TEXT)
    d.text((x + 20, y + 70), desc, font=font, fill=SECONDARY)
    # toolbar line
    d.rectangle([x + 20, y + 120, x + 360, y + 150], fill=(245, 245, 245), outline=BORDER)
    d.text((x + 30, y + 127), 'Navbar / Breadcrumb / Filtros', font=small_font, fill=SECONDARY)
    # buttons area
    d.rectangle([x + 20, y + 160, x + 170, y + 205], fill=(227, 242, 253), outline=ACCENT)
    d.text((x + 30, y + 168), 'Botón MUI', font=small_font, fill=ACCENT)
    d.rectangle([x + 195, y + 160, x + 330, y + 205], fill=(255, 249, 196), outline=(245, 149, 0))
    d.text((x + 205, y + 168), 'Filtro/Orden', font=small_font, fill=(245, 149, 0))
    # content blocks
    for j in range(3):
        block_y = y + 230 + j * 90
        d.rectangle([x + 20, block_y, x + 360, block_y + 70], fill=(245, 245, 245), outline=BORDER)
        d.text((x + 25, block_y + 10), f'Caja de contenido {j + 1}', font=small_font, fill=TEXT)
        d.text((x + 25, block_y + 36), 'Componentes MUI', font=small_font, fill=SECONDARY)

# draw a header at top
header_text = 'Wireframe de pantallas MUI para Gestor de Tareas ICE'
d.rectangle([0, 0, WIDTH, 70], fill=(13, 71, 161))
d.text((30, 18), header_text, font=title_font, fill=(255, 255, 255))

def arrow(start, end):
    d.line([start, end], fill=ACCENT, width=4)
    sx, sy = start
    ex, ey = end
    # arrow head
    if ex == sx:
        sign = 1 if ey > sy else -1
        d.polygon([(ex-8, ey-sign*15), (ex+8, ey-sign*15), (ex, ey)], fill=ACCENT)
    elif ey == sy:
        sign = 1 if ex > sx else -1
        d.polygon([(ex-sign*15, ey-8), (ex-sign*15, ey+8), (ex, ey)], fill=ACCENT)

# draw process arrows
arrow((margin + card_w // 2, margin + card_h + 10), (margin + card_w // 2, margin + card_h + 60))
arrow((margin + card_w + space + card_w // 2, margin + card_h + 10), (margin + card_w + space + card_w // 2, margin + card_h + 60))

img.save('ux-wireframe.png')
print('Generated ux-wireframe.png')
