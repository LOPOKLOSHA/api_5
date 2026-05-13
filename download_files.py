from Google import Create_Service
from googleapiclient.http import MediaIoBaseDownload
from io import BytesIO
import os

CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive']


def download_file(file_id, filename):
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    os.makedirs('Download', exist_ok=True)
    file_path = os.path.join('Download', filename)

    request = service.files().get_media(fileId=file_id)
    fh = BytesIO()
    downloader = MediaIoBaseDownload(fh, request)

    done = False
    while not done:
        status, done = downloader.next_chunk()
        print(f"Скачано {int(status.progress() * 100)}%")

    fh.seek(0)
    with open(file_path, 'wb') as f:
        f.write(fh.read())

    print(f"\nСкачан: {filename}")


def main():
    file_id = input('Введите Id файла для скачивания: ')
    file_name = input('Введите имя файла для скачивания: ')
    download_file(file_id, file_name)


if __name__ == '__main__':
    main()