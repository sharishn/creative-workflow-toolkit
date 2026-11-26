"""Shift SRT cue timestamps in milliseconds."""
import argparse,re
from pathlib import Path
STAMP=r'(\d{2,}):(\d{2}):(\d{2}),(\d{3})'
def shift_stamp(stamp, offset):
    h,m,s,ms=map(int,re.fullmatch(STAMP,stamp).groups()); total=max(0,((h*60+m)*60+s)*1000+ms+offset)
    h,total=divmod(total,3600000); m,total=divmod(total,60000); s,ms=divmod(total,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
def shift_srt(text, offset):
    pattern=rf'(?m)^({STAMP})\s+-->\s+({STAMP})(?=\s|$)'
    return re.sub(pattern,lambda m: shift_stamp(m.group(1),offset)+' --> '+shift_stamp(m.group(6),offset),text)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('input'); p.add_argument('output'); p.add_argument('--offset',type=int,required=True); a=p.parse_args(); src=Path(a.input); dst=Path(a.output)
    if src.resolve()==dst.resolve(): p.error('Use a different output path')
    dst.write_text(shift_srt(src.read_text(encoding='utf-8-sig'),a.offset),encoding='utf-8')
