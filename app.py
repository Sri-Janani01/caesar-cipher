from flask import Flask, render_template, request
import os

app = Flask(__name__)

def caesar_cipher(text, shift, mode):
    result = ""
    
    # If decrypting, reverse the shift
    if mode == "decrypt":
        shift = -shift
    
    for char in text:
        if char.isalpha():
            # Get the base (65 for uppercase, 97 for lowercase)
            base = 65 if char.isupper() else 97
            # Shift the character and wrap around using modulo
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            # Keep spaces, numbers, symbols as they are
            result += char
    
    return result

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    message = ""
    shift = 3
    mode = "encrypt"

    if request.method == 'POST':
        message = request.form.get('message', '')
        shift = int(request.form.get('shift', 3))
        mode = request.form.get('mode', 'encrypt')
        result = caesar_cipher(message, shift, mode)

    return render_template('index.html',
                           result=result,
                           message=message,
                           shift=shift,
                           mode=mode)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5003)))