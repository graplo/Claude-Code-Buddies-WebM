#!/usr/bin/env python3
"""
Generate animated WebM files for all Claude Code buddy sprites.
Output: one WebM per species with transparent background.
Requires: python-pillow, ffmpeg
Usage: python buddy_webm.py
"""

import os
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

SPECIES = [
    'duck', 'goose', 'blob', 'cat', 'dragon', 'octopus', 'owl', 'penguin',
    'turtle', 'snail', 'ghost', 'axolotl', 'capybara', 'cactus', 'robot',
    'rabbit', 'mushroom', 'chonk',
]

EYE = '·'
EYES = ['·', '✦', '×', '◉', '@', '°']

BODIES = {
    'duck': [
        ['            ', '    __      ', '  <(· )___  ', '   (  ._>   ', '    `--´    '],
        ['            ', '    __      ', '  <(· )___  ', '   (  ._>   ', '    `--´~   '],
        ['            ', '    __      ', '  <(· )___  ', '   (  .__>  ', '    `--´    '],
    ],
    'goose': [
        ['            ', '     (·>    ', '     ||     ', '   _(__)_   ', '    ^^^^    '],
        ['            ', '    (·>     ', '     ||     ', '   _(__)_   ', '    ^^^^    '],
        ['            ', '     (·>>   ', '     ||     ', '   _(__)_   ', '    ^^^^    '],
    ],
    'blob': [
        ['            ', '   .----.   ', '  ( ·  · )  ', '  (      )  ', '   `----´   '],
        ['            ', '  .------.  ', ' (  ·  ·  ) ', ' (        ) ', '  `------´  '],
        ['            ', '    .--.    ', '   (·  ·)   ', '   (    )   ', '    `--´    '],
    ],
    'cat': [
        ['            ', '   /\\_/\\    ', '  ( ·   ·)  ', '  (  ω  )   ', '  (")_(")   '],
        ['            ', '   /\\_/\\    ', '  ( ·   ·)  ', '  (  ω  )   ', '  (")_(")~  '],
        ['            ', '   /\\-/\\    ', '  ( ·   ·)  ', '  (  ω  )   ', '  (")_(")   '],
    ],
    'dragon': [
        ['            ', '  /^\\  /^\\  ', ' <  ·  ·  > ', ' (   ~~   ) ', '  `-vvvv-´  '],
        ['            ', '  /^\\  /^\\  ', ' <  ·  ·  > ', ' (        ) ', '  `-vvvv-´  '],
        ['   ~    ~   ', '  /^\\  /^\\  ', ' <  ·  ·  > ', ' (   ~~   ) ', '  `-vvvv-´  '],
    ],
    'octopus': [
        ['            ', '   .----.   ', '  ( ·  · )  ', '  (______)  ', '  /\\/\\/\\/\\  '],
        ['            ', '   .----.   ', '  ( ·  · )  ', '  (______)  ', '  \\/\\/\\/\\/  '],
        ['     o      ', '   .----.   ', '  ( ·  · )  ', '  (______)  ', '  /\\/\\/\\/\\  '],
    ],
    'owl': [
        ['            ', '   /\\  /\\   ', '  ((·)(·))  ', '  (  ><  )  ', '   `----´   '],
        ['            ', '   /\\  /\\   ', '  ((·)(·))  ', '  (  ><  )  ', '   .----.   '],
        ['            ', '   /\\  /\\   ', '  ((·)(-))  ', '  (  ><  )  ', '   `----´   '],
    ],
    'penguin': [
        ['            ', '  .---.     ', '  (·>·)     ', ' /(   )\\    ', '  `---´     '],
        ['            ', '  .---.     ', '  (·>·)     ', ' |(   )|    ', '  `---´     '],
        ['  .---.     ', '  (·>·)     ', ' /(   )\\    ', '  `---´     ', '   ~ ~      '],
    ],
    'turtle': [
        ['            ', '   _,--._   ', '  ( ·  · )  ', ' /[______]\\ ', '  ``    ``  '],
        ['            ', '   _,--._   ', '  ( ·  · )  ', ' /[______]\\ ', '   ``  ``   '],
        ['            ', '   _,--._   ', '  ( ·  · )  ', ' /[======]\\ ', '  ``    ``  '],
    ],
    'snail': [
        ['            ', ' ·    .--.  ', '  \\  ( @ )  ', '   \\_`--´   ', '  ~~~~~~~   '],
        ['            ', '  ·   .--.  ', '  |  ( @ )  ', '   \\_`--´   ', '  ~~~~~~~   '],
        ['            ', ' ·    .--.  ', '  \\  ( @  ) ', '   \\_`--´   ', '   ~~~~~~   '],
    ],
    'ghost': [
        ['            ', '   .----.   ', '  / ·  · \\  ', '  |      |  ', '  ~`~``~`~  '],
        ['            ', '   .----.   ', '  / ·  · \\  ', '  |      |  ', '  `~`~~`~`  '],
        ['    ~  ~    ', '   .----.   ', '  / ·  · \\  ', '  |      |  ', '  ~~`~~`~~  '],
    ],
    'axolotl': [
        ['            ', '}~(______)~{', '}~(· .. ·)~{', '  ( .--. )  ', '  (_/  \\_)  '],
        ['            ', '~}(______){~', '~}(· .. ·){~', '  ( .--. )  ', '  (_/  \\_)  '],
        ['            ', '}~(______)~{', '}~(· .. ·)~{', '  (  --  )  ', '  ~_/  \\_~  '],
    ],
    'capybara': [
        ['            ', '  n______n  ', ' ( ·    · ) ', ' (   oo   ) ', '  `------´  '],
        ['            ', '  n______n  ', ' ( ·    · ) ', ' (   Oo   ) ', '  `------´  '],
        ['    ~  ~    ', '  u______n  ', ' ( ·    · ) ', ' (   oo   ) ', '  `------´  '],
    ],
    'cactus': [
        ['            ', ' n  ____  n ', ' | |·  ·| | ', ' |_|    |_| ', '   |    |   '],
        ['            ', '    ____    ', ' n |·  ·| n ', ' |_|    |_| ', '   |    |   '],
        [' n        n ', ' |  ____  | ', ' | |·  ·| | ', ' |_|    |_| ', '   |    |   '],
    ],
    'robot': [
        ['            ', '   .[||].   ', '  [ ·  · ]  ', '  [ ==== ]  ', '  `------´  '],
        ['            ', '   .[||].   ', '  [ ·  · ]  ', '  [ -==- ]  ', '  `------´  '],
        ['     *      ', '   .[||].   ', '  [ ·  · ]  ', '  [ ==== ]  ', '  `------´  '],
    ],
    'rabbit': [
        ['            ', '   (\\__/)   ', '  ( ·  · )  ', ' =(  ..  )= ', '  (")__(")  '],
        ['            ', '   (|__/)   ', '  ( ·  · )  ', ' =(  ..  )= ', '  (")__(")  '],
        ['            ', '   (\\__/)   ', '  ( ·  · )  ', ' =( .  . )= ', '  (")__(")  '],
    ],
    'mushroom': [
        ['            ', ' .-o-OO-o-. ', '(__________)', '   |·  ·|   ', '   |____|   '],
        ['            ', ' .-O-oo-O-. ', '(__________)', '   |·  ·|   ', '   |____|   '],
        ['   . o  .   ', ' .-o-OO-o-. ', '(__________)', '   |·  ·|   ', '   |____|   '],
    ],
    'chonk': [
        ['            ', '  /\\    /\\  ', ' ( ·    · ) ', ' (   ..   ) ', '  `------´  '],
        ['            ', '  /\\    /|  ', ' ( ·    · ) ', ' (   ..   ) ', '  `------´  '],
        ['            ', '  /\\    /\\  ', ' ( ·    · ) ', ' (   ..   ) ', '  `------´~ '],
    ],
}

FONT_SIZE = 14
COLOR = (189, 147, 249, 255)
BG = (0, 0, 0, 0)
FRAME_DURATION = 400
OUTPUT_DIR = 'buddies'


def find_font():
    candidates = [
        '/usr/share/fonts/TTF/JetBrainsMono-Regular.ttf',
        '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
        '/usr/share/fonts/dejavu/DejaVuSansMono.ttf',
        '/usr/share/fonts/TTF/DejaVuSansMono.ttf',
        '/usr/share/fonts/nerd-fonts-complete/TTF/JetBrainsMonoNerdFont-Regular.ttf',
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def render_frames(species, font, char_w, line_h):
    frames_data = BODIES[species]
    images = []
    max_cols = max(len(line) for frame in frames_data for line in frame)
    max_rows = max(len(frame) for frame in frames_data)
    img_w = max_cols * char_w + 8
    img_h = max_rows * line_h + 8

    for fi, frame in enumerate(frames_data):
        img = Image.new('RGBA', (img_w, img_h), BG)
        draw = ImageDraw.Draw(img)
        eye = EYES[fi % len(EYES)]
        for ri, line in enumerate(frame):
            draw.text((4, 4 + ri * line_h), line.replace(EYE, eye), font=font, fill=COLOR)
        images.append(img)

    return images


def save_webm(species, images, tmpdir):
    sp_dir = os.path.join(tmpdir, species)
    os.makedirs(sp_dir)

    frame_paths = []
    for i, img in enumerate(images):
        path = os.path.join(sp_dir, f'frame_{i:03d}.png')
        img.save(path)
        frame_paths.append(path)

    concat_file = os.path.join(sp_dir, 'concat.txt')
    with open(concat_file, 'w') as f:
        for _ in range(10):
            for path in frame_paths:
                f.write(f"file '{path}'\n")
                f.write(f"duration {FRAME_DURATION/1000:.2f}\n")

    out_path = os.path.join(OUTPUT_DIR, f'{species}.webm')
    cmd = [
        'ffmpeg', '-y',
        '-f', 'concat', '-safe', '0', '-i', concat_file,
        '-c:v', 'libvpx-vp9',
        '-pix_fmt', 'yuva420p',
        '-b:v', '0', '-crf', '10',
        '-loop', '0',
        '-an',
        out_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return out_path


def main():
    font_path = find_font()
    if not font_path:
        print('No monospace font found. Install ttf-jetbrains-mono or ttf-dejavu.')
        return

    font = ImageFont.truetype(font_path, FONT_SIZE)
    bbox = font.getbbox('M')
    char_w = bbox[2] - bbox[0]
    char_h = bbox[3] - bbox[1]
    line_h = char_h + 4

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f'Font: {font_path}')
    print(f'Output: ./{OUTPUT_DIR}/')
    print()

    with tempfile.TemporaryDirectory() as tmpdir:
        for sp in SPECIES:
            print(f'  {sp}...', end=' ', flush=True)
            images = render_frames(sp, font, char_w, line_h)
            out = save_webm(sp, images, tmpdir)
            size = os.path.getsize(out)
            print(f'✓ {size/1024:.1f} KB')

    print(f'\nDone! 18 WebM saved to ./{OUTPUT_DIR}/')


if __name__ == '__main__':
    main()
