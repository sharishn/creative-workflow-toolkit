"""Generate display-referred creative 3D LUTs."""
import argparse

def transform(rgb, contrast, saturation):
    luma = sum(v*w for v,w in zip(rgb,(.2126,.7152,.0722)))
    return tuple(max(0,min(1,((luma+(v-luma)*saturation)-.5)*contrast+.5)) for v in rgb)

def write_lut(path, size=33, contrast=1, saturation=1):
    if not 2 <= size <= 65 or contrast < 0 or saturation < 0:
        raise ValueError('Invalid LUT parameters')
    with open(path,'w',encoding='utf-8') as f:
        f.write(f'TITLE "Creative Workflow"\nLUT_3D_SIZE {size}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        for b in range(size):
            for g in range(size):
                for r in range(size):
                    rgb=transform(tuple(v/(size-1) for v in (r,g,b)),contrast,saturation)
                    f.write(' '.join(f'{v:.6f}' for v in rgb)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('output'); p.add_argument('--size',type=int,default=33); p.add_argument('--contrast',type=float,default=1); p.add_argument('--saturation',type=float,default=1); a=p.parse_args(); write_lut(a.output,a.size,a.contrast,a.saturation)
