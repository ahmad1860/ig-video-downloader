from flask import Flask, request, send_file
import requests
import os

app = Flask(__name__)

@app.route('/download', methods=['POST'])
def download_video():
    video_url = request.json.get("videoUrl")
    if not video_url:
        return {"error": "Missing videoUrl"}, 400

    try:
        filename = "temp_video.mp4"
        response = requests.get(video_url, stream=True)
        response.raise_for_status()

        with open(filename, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return send_file(filename, mimetype="video/mp4")

    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == "__main__":
    app.run(port=5000)
