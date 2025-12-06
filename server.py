from flask import Flask, request, send_from_directory
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = 'screenshots'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/', methods=['GET'])
def index():
    screenshots = [f for f in os.listdir(UPLOAD_FOLDER) if f.endswith('.png')]
    screenshots.sort(reverse=True)
    count = len(screenshots)
    
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Screenshots</title>
    <meta http-equiv="refresh" content="30">
    <style>
        body {{ font-family: Arial; margin: 40px; background: #f0f0f0; }}
        .container {{ max-width: 1000px; margin: auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; text-align: center; }}
        .status {{ text-align: center; background: #e8f4f8; padding: 20px; border-radius: 8px; margin-bottom: 30px; }}
        img {{ max-width: 900px; width: 100%; height: auto; display: block; margin: 20px auto; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.15); }}
        .timestamp {{ text-align: center; color: #666; font-size: 14px; margin-top: 5px; font-family: monospace; }}
        .no-screenshots {{ text-align: center; color: #999; font-size: 18px; padding: 50px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Screenshots</h1>
        <div class="status">
            <p> Last update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>Total screenshots: <strong style='color: #ff4444;'>{count}</strong></p>
        </div>
"""
    
    if screenshots:
        for img in screenshots:
            html += f"""
            <img src="/screenshots/{img}" alt="Screenshot">
            <div class="timestamp">{img}</div>
            """
    else:
        html += '<div class="no-screenshots">⏳ Waiting for screenshots...</div>'
    
    html += """
    </div>
</body>
</html>"""
    return html

@app.route('/screenshots/<path:filename>')
def serve_screenshot(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/upload', methods=['POST'])
def upload():
    try:
        if 'screenshot' in request.files:
            file = request.files['screenshot']
            if file and file.filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                file.save(filepath)
                return {'status': 'success', 'filename': filename}
        return {'status': 'error'}, 400
    except:
        return {'status': 'error'}, 500

if __name__ == '__main__':
    print("Starting HTTPS-compatible server...")
    app.run(host='0.0.0.0', port=5000, debug=False)