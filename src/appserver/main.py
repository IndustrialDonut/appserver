from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from datetime import datetime

from pathlib import PureWindowsPath
import os
import shutil

app = FastAPI()

class Application(BaseModel):
    name: str
    last_updated: datetime
    install_path: PureWindowsPath
    auto_start: bool


apps = [
    Application(name='lookup', last_updated=datetime.now(), install_path=PureWindowsPath(r'C:\Program Files\lookupv6'), auto_start=True),
    Application(name='postghost', last_updated=datetime.now(), install_path=PureWindowsPath('C:\\IDK'), auto_start=False),
]


@app.get('/apps')
def apps_index() -> list[Application]:
    return apps


@app.get('/apps/{app_name}/{app_semver_string}')
def apps_download(app_name: str, app_semver_string: str):
    if app_name == 'lookup':
        output_filename = 'lookup.tar.gz'
        output_path = f'temp/{output_filename}'
        input_path = 'apps/lookup'

        make_archive(input_path, output_path)
        return FileResponse(path=output_path, filename=output_filename)


def make_archive(source, destination):
    base = os.path.basename(destination)
    name = base.split('.')[0]
    format = base.split('.')[1]
    archive_from = os.path.dirname(source)
    archive_to = os.path.basename(source.strip(os.sep))
    shutil.make_archive(name, format, archive_from, archive_to)
    shutil.move('%s.%s'%(name,format), destination)

# t = shutil.make_archive('temp', format='gztar', root_dir='./apps/lookup', verbose=True)
# print(t)

# if os.path.exists('temp/temp.tar.gz'):
#     os.remove('temp/temp.tar.gz')
# new_path = shutil.move('temp.tar.gz', 'temp/')