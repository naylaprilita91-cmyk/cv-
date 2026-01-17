from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/tentang')
def tentang():
    return render_template('tentang.html')

@app.route('/pendidikan')
def pendidikan():
    return render_template('pendidikan.html')

@app.route('/pengalaman')
def pengalaman():
    return render_template('pengalaman.html')

@app.route('/keahlian')
def keahlian():
    return render_template('keahlian.html')

@app.route('/kontak')
def kontak():
    return render_template('kontak.html')

@app.route('/download')
def download_page():
    return render_template('download.html')

@app.route('/download/file/<filename>')
def download_file(filename):
    return send_from_directory(
        'static',
        filename,
        as_attachment=True )

if __name__ == '__main__':
    app.run(debug=True)
