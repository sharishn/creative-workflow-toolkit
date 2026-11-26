# Creative Workflow Toolkit

An early-stage open-source toolkit for independent video editors and motion designers. No external Python dependencies are required for the included Python tools.

## Tools
- `python tools/lut.py grade.cube --contrast 1.1 --saturation 0.9`: generate a creative RGB 3D LUT for normalized display-referred footage; not a log conversion LUT.
- `python tools/subtitles.py input.srt output.srt --offset 250`: shift subtitle timestamps by 250 milliseconds, clamping negative times to zero.
- `python tools/proxy.py input.mov output.mp4`: create a 720p H.264 proxy; requires FFmpeg on PATH.
- After Effects: run `after-effects/organize.jsx` via File > Scripts > Run Script File. Organizes root-level footage and compositions into folders without changing timeline layers.

Use copies of your media and projects. Python 3.9+ recommended. Run tests with `python -m unittest discover -s tests` from the repository root.

## Status
Initial release; no adoption metrics are claimed. Contributions and reproducible bug reports are welcome. After Effects and FFmpeg integration need host testing.
