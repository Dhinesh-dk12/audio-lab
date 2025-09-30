import os
import subprocess
import tempfile
import threading
from flask import Flask, request, render_template, send_file
from mimetypes import guess_type

app = Flask(__name__)
TEMP_DIR = tempfile.mkdtemp()
print(f"temp dir: {TEMP_DIR}")


@app.route("/")
def index_page():
    return render_template("index.html")
@app.route("/", methods=['POST'])
def redirect_page():
    convert_button = request.form.get("convertButton")
    if convert_button == "convertBtn":
        return render_template("convert.html")

@app.route("/convert", methods=['POST'])
def convertion_page():
    uploaded_file = request.files.get('fileName')
    file_format = request.form.get('fileFormat')
    bitrate = request.form.get('fileBitrate')
    audio_channel = request.form.get('audioChannel')
    sample_rate = request.form.get('sampleRate')
    if not uploaded_file:
        return "you are not uploaded file.. so please upload your file to process..."
    bitrate = bitrate + "k"
    fetch_channel = {"Mono": "1", "Stereo": "2", "4.0": "4", "4.1": "5", "5.1": "6"}
    fetched_channel = fetch_channel[audio_channel]

    # Save uploaded file to TEMP_DIR
    input_path = os.path.join(TEMP_DIR, uploaded_file.filename)
    uploaded_file.save(input_path)
    root, _ = os.path.splitext(uploaded_file.filename)
    output_filename = root + '.' + file_format
    output_path = os.path.join(TEMP_DIR, output_filename)

    # Run ffmpeg in background
    def run_ffmpeg():
        process = subprocess.Popen(
            ['ffmpeg', '-i', input_path, '-ac', fetched_channel, '-b:a', bitrate, '-ar', sample_rate, output_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True
        )
        for line in process.stderr:
            print(f"ffmpeg progress: {line.strip()}")

        return_code = process.wait()
        if return_code == 0 and os.path.exists(input_path):
            os.remove(input_path)

    threading.Thread(target=run_ffmpeg, daemon=True).start()

    file_info = {
        "name": output_filename,
        "size": f"{os.path.getsize(input_path) / 1024:.2f} KB",
        "file format": file_format}
    return render_template("download.html", filename=output_filename, file_info=file_info)


@app.route("/check/<filename>")
def check_file(filename):
    file_path = os.path.join(TEMP_DIR, filename)
    return {"ready": os.path.exists(file_path)}


@app.route("/download/<filename>")
def download_file(filename):
    file_path = os.path.join(TEMP_DIR, filename)
    if os.path.exists(file_path):
        # Try to guess mimetype automatically
        mime_type, _ = guess_type(file_path)
        if mime_type is None:
            # fallback for uncommon formats
            ext = filename.rsplit(".", 1)[-1].lower()
            extra_mime = {
                "eac3": "audio/eac3",
                "ac3": "audio/ac3",
                "mp3": "audio/mpeg",
                "flac": "audio/flac"
            }
            mime_type = extra_mime.get(ext, "application/octet-stream")

        return send_file(file_path, mimetype=mime_type, as_attachment=True)
    return "File not found", 404


if __name__ == '__main__':
    app.run(debug=True)
