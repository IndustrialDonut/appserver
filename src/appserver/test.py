import shutil
import os


t = shutil.make_archive('temp', format='gztar', root_dir='apps/lookup', verbose=True)
if os.path.exists('temp/temp.tar.gz'):
    os.remove('temp/temp.tar.gz')
shutil.move('temp.tar.gz', 'temp/')

print(t)