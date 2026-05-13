from Google import Create_Service

CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive']


def make_public_and_get_link(file_id):
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    permission = {
        'type': 'anyone',
        'role': 'reader'
    }

    service.permissions().create(
        fileId=file_id,
        body=permission
    ).execute()

    file = service.files().get(
        fileId=file_id,
        fields='webViewLink'
    ).execute()

    return file['webViewLink']


def main():
    file_id = input('Введите Id файла для получения ссылки на файл: ')
    make_public_and_get_link(file_id)


if __name__ == '__main__':
    main()