from Google import Create_Service,MediaFileUpload

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive']


def upload_file():
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    for root, dirs, files in walk('upload'):
        for filename in files:
            file_path = path.join(root, filename)
            mimetype, _ = mimetypes.guess_type(file_path)
            if mimetype is None:
                mimetype = 'application/octet-stream'
            media = MediaFileUpload(file_path, mimetype=mimetype, resumable=True)
            file_metadata = {
                'name': filename,
                'parents': ['1-D_Z3aknRhqnOMYHveibBTQqP-nm2qAj']
            }
            if filename not in existing_files:
                service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields='id'
                ).execute()
                print(f"Загружен: {filename}")
            else:
                service.files().update(
                    fileId=existing_files[filename],
                    media_body=media
                ).execute()
                print(f"Обновлён: {filename}")


def main():
    upload_file()


if __name__ == '__main__':
    main()