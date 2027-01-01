"""Render two terminal-style demo images from actual project output (requires Pillow)."""
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
font_path = Path('C:/Windows/Fonts/consola.ttf')
font = ImageFont.truetype(str(font_path), 22) if font_path.exists() else ImageFont.load_default()
for name, args in [('01-parser', ['logsentry.py']), ('02-tests', ['-m', 'unittest', '-v'])]:
    result = subprocess.run([sys.executable, *args], cwd=root, capture_output=True, text=True)
    output = (result.stdout + result.stderr).strip()
    lines = [f'> python {" ".join(args)}', '', *output.splitlines()]
    image = Image.new('RGB', (1200, max(340, 100 + 34 * len(lines))), '#101827')
    draw = ImageDraw.Draw(image)
    draw.text((35, 20), 'LogSentry | Week 1 demo', font=font, fill='#60d5ff')
    for index, line in enumerate(lines):
        draw.text((35, 75 + index * 34), line, font=font, fill='#e6edf7')
    image.save(root / f'{name}.png')
    if result.returncode:
        raise SystemExit(result.returncode)
