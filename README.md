# File Server

A FastAPI-based file server that accepts uploads from device B and returns file URLs.

## Features

- Upload files from device B to device A
- Return accessible URLs for uploaded files
- Download files using provided URLs

## Endpoints

- `POST /upload` - Upload a file and receive a URL
- `GET /files/{filename}` - Download a file by its filename
- `GET /` - Health check endpoint

## Usage

1. Start the server:
   ```
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

2. From device B, upload a file using:
   ```
   curl -X POST -F "file=@path/to/your/file" http://device-a-ip:8000/upload
   ```

3. The server will return a JSON response containing the file URL that can be used to access the uploaded file.

## Example Response

```
{
  "filename": "unique-generated-filename.ext",
  "original_filename": "original-filename.ext",
  "file_url": "http://localhost:8000/files/unique-generated-filename.ext",
  "message": "File uploaded successfully"
}
```