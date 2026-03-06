from flask import Flask, render_template, request, jsonify
import os
import shutil

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/organize', methods=['POST'])
def organize_files():
    try:
        data = request.json
        folder_path = data.get('folder_path', '.')
        
        if not os.path.exists(folder_path):
            return jsonify({'success': False, 'message': 'Folder does not exist!'})
        
        organized_count = 0
        
        # Loop through files
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)
            if os.path.isfile(file_path):
                
                # Get file extension
                ext = file.split(".")[-1]
                
                # Skip files without extension
                if "." not in file:
                    continue
                
                # Create folder if not exists
                ext_folder = os.path.join(folder_path, ext)
                if not os.path.exists(ext_folder):
                    os.makedirs(ext_folder)
                
                # Move file
                shutil.move(file_path, os.path.join(ext_folder, file))
                organized_count += 1
        
        return jsonify({
            'success': True, 
            'message': f'Successfully organized {organized_count} files!'
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
