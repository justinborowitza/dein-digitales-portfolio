"""Render the approved, anonymized portfolio excerpt from a local source video.

Usage: python tools/prepare-pforten-video.py /path/to/source.mp4
Requires ffmpeg and ffprobe on PATH. The original is never copied into the site.
The fixed crops/timings apply only to the reviewed 576x1024 source recording.
"""
import argparse
import json
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('source', type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
output = root / 'dist/assets/projects/pforten-app'
output.mkdir(parents=True, exist_ok=True)
probe = json.loads(subprocess.check_output([
    'ffprobe', '-v', 'error', '-select_streams', 'v:0',
    '-show_entries', 'stream=width,height', '-of', 'json', str(args.source)
]))['streams'][0]
if (probe['width'], probe['height']) != (576, 1024):
    raise SystemExit('This source needs a new review: expected 576x1024 pixels.')

# Header regions are strongly blurred before the second crop removes them.
# Shot A: language changes; Shot B: empty entry forms, before later typed input.
# Neither shot includes browser chrome, the brand/location header, the burned-in
# caption, the keyboard, or the later departure form containing typed values.
filters = (
    '[0:v]trim=start=5.2:end=10.8,setpts=(PTS-STARTPTS)/1.6,split=2[a0][a1];'
    '[a1]crop=576:290:0:0,boxblur=40:3[ab];'
    '[a0][ab]overlay=0:0,crop=500:300:0:290,setsar=1,fps=30[a];'
    '[0:v]trim=start=15.0:end=19.8,setpts=(PTS-STARTPTS)/1.6,split=2[b0][b1];'
    '[b1]crop=576:184:0:0,boxblur=40:3[bb];'
    '[b0][bb]overlay=0:0,crop=560:336:0:184,scale=500:300,setsar=1,fps=30[b];'
    '[a][b]concat=n=2:v=1:a=0,format=yuv420p[v]'
)
video = output / 'pforten-app-demo.mp4'
subprocess.run([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(args.source),
    '-filter_complex', filters, '-map', '[v]', '-an', '-map_metadata', '-1',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
    '-movflags', '+faststart', str(video)
], check=True)
subprocess.run([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-ss', '12',
    '-i', str(args.source), '-vf', 'crop=500:300:0:270',
    '-frames:v', '1', '-update', '1', '-map_metadata', '-1',
    '-c:v', 'libwebp', '-quality', '88', str(output / 'pforten-app-poster.webp')
], check=True)
print(f'Rendered {video.name}: {video.stat().st_size:,} bytes')
