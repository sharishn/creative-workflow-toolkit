"""Generate an editing proxy with FFmpeg, without overwriting output."""
import argparse,subprocess,shutil
from pathlib import Path
def command(src,dst):
    if Path(src).resolve()==Path(dst).resolve(): raise ValueError('Output must differ from input')
    return ['ffmpeg','-n','-i',src,'-map','0:v:0','-map','0:a?','-vf','scale=-2:720','-c:v','libx264','-preset','fast','-crf','23','-c:a','aac','-b:a','128k',dst]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('input'); p.add_argument('output'); a=p.parse_args()
    if not shutil.which('ffmpeg'): p.error('Install FFmpeg and add it to PATH')
    subprocess.run(command(a.input,a.output),check=True)
