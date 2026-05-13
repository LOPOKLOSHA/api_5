CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive']


def create_folder(folder_id):
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    file_metadata = {
    'name': 'Projects',
    'mimeType': 'application/vnd.google-apps.folder',
    }
    file_metadata = {
    'name': 'Python',
    'mimeType': 'application/vnd.google-apps.folder',
    'parents': [f"'{folder_id}'"]
    }
    service.files().create(body=file_metadata).execute()


def main():
    folder_id = input('Введите id родительской папки: ')
    create_folder(folder_id)


if __name__ == '__main__':
    main()