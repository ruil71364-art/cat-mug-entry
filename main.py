from pathlib import Path
import shutil

src = Path(__file__).with_name('makefun-cat-entry.jpg')
dst = Path(__file__).with_name('output.jpg')
shutil.copyfile(src, dst)
print(dst)
