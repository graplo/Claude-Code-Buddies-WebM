 Claude Code Buddies — WebM Generator
 
Animated WebM files for all 18 [Claude Code `/buddy`](https://gist.github.com/zmxv/7f83671f860c15be02f45b07fee207fc) sprites, rendered with transparent background.
 
Originally an Anthropic April Fools 2026 easter egg — accidentally leaked via npm source map before launch. The ASCII sprites were extracted from the leaked source and converted to WebM using Python + ffmpeg.
 
![buddies preview](preview.gif)
 
## Output
 
18 WebM files, one per species:
 
`duck` `goose` `blob` `cat` `dragon` `octopus` `owl` `penguin` `turtle` `snail` `ghost` `axolotl` `capybara` `cactus` `robot` `rabbit` `mushroom` `chonk`
 
- Transparent background (VP9 + alpha channel)
- ~14–16 KB per file
- Color: Dracula purple `#bd93f9`
 
## Requirements
 
- Python 3.x
- [Pillow](https://pillow.readthedocs.io/) — image rendering
- [ffmpeg](https://ffmpeg.org/) — WebM encoding
- A monospace TTF font (JetBrains Mono or DejaVu Sans Mono)
 
### Install dependencies
 
**Arch / CachyOS:**
```bash
sudo pacman -S python-pillow ffmpeg ttf-jetbrains-mono
```
 
**Debian / Ubuntu:**
```bash
sudo apt install python3-pillow ffmpeg fonts-dejavu
```
 
**pip:**
```bash
pip install Pillow
```
 
## Usage
 
```bash
python buddy_webm.py
```
 
Generates a `buddies/` folder with all 18 WebM files.
 
## Customization
 
Open `buddy_webm.py` and change these values at the top:
 
```python
# Color (hex RGBA)
COLOR = (189, 147, 249, 255)   # Dracula purple #bd93f9
 
# Animation speed (milliseconds per frame)
FRAME_DURATION = 400
 
# Font size
FONT_SIZE = 14
 
# Output folder
OUTPUT_DIR = 'buddies'
```
 
To change the font, edit `find_font()` and add your font path:
 
```python
def find_font():
    candidates = [
        '/path/to/your/font.ttf',
        ...
    ]
```
 
## Use in HTML
 
```html
<video src="buddies/penguin.webm" autoplay loop muted playsinline></video>
```
 
The transparent background works on any page color without black borders.
 
## Credits
 
- ASCII sprites extracted from [Claude Code source leak](https://gist.github.com/zmxv/7f83671f860c15be02f45b07fee207fc) by zmxv
- Original `/buddy` feature by Anthropic
- WebM generator by [Graplo](https://graplo.github.io) (vibe coded with Claude)
 


| [![Graplo](https://github.com/graplo.png?size=70)](https://github.com/graplo) |
| --- |
| [Graplo](https://github.com/graplo) |

## License

[MIT License](./LICENSE)
