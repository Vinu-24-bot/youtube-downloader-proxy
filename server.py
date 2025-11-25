from flask import Flask, request, jsonify
import os
import uuid
from yt_dlp import YoutubeDL

app = Flask(__name__)

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@app.route("/api/download", methods=["GET"])
def download_video():
    url = request.args.get("url")
    if not url:
        return jsonify({"error": "Missing url"}), 400

    try:
        video_id = str(uuid.uuid4())
        file_path = f"{DOWNLOAD_DIR}/{video_id}.mp4"

        ydl_opts = {"format": "mp4", "outtmpl": file_path}
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        public_url = f"{request.host_url}{file_path}"

        return jsonify({"download_url": public_url})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/downloads/<path:filename>")
def serve_file(filename):
    return app.send_static_file(f"downloads/{filename}")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
