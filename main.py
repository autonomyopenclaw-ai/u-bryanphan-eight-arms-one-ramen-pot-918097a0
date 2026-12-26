import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTDIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUTDIR, exist_ok=True)
shutil.copyfile(SOURCE, os.path.join(OUTDIR, "entry.png"))
