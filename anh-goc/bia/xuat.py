import sys
from PIL import Image
src, ten, crop = sys.argv[1], sys.argv[2], sys.argv[3]
o = 'site/assets/img/bia/'
im = Image.open(src).convert('RGB')
im.save(o+ten+'.webp', quality=80, method=6); im.save(o+ten+'.jpg', quality=82, optimize=True, progressive=True)
n = im.resize((900, round(im.height*900/im.width)), Image.LANCZOS)
n.save(o+ten+'-900.webp', quality=80, method=6)
c = im.crop(tuple(map(int, crop.split(','))))
c.save(o+ten+'-dt.webp', quality=80, method=6); c.save(o+ten+'-dt.jpg', quality=82, optimize=True, progressive=True)
print(ten, im.size, c.size)
