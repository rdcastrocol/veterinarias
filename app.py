from flask import Flask, render_template, request, jsonify
from database import init_db, save_contacto

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/contacto', methods=['POST'])
def api_contacto():
    data = request.get_json()
    
    nombre = data.get('nombre')
    email = data.get('email')
    telefono = data.get('telefono', '')
    mensaje = data.get('mensaje')
    
    if not nombre or not email or not mensaje:
        return jsonify({'success': False, 'message': 'Por favor complete todos los campos requeridos'})
    
    try:
        save_contacto(nombre, email, telefono, mensaje)
        return jsonify({'success': True, 'message': '¡Gracias por contactarnos! Te responderemos pronto.'})
    except Exception as e:
        return jsonify({'success': False, 'message': 'Error al guardar el mensaje. Intente nuevamente.'})

@app.route('/api/chatbot', methods=['POST'])
def api_chatbot():
    data = request.get_json()
    mensaje = data.get('mensaje', '').lower()
    
    respuestas = {
        'hola': '¡Hola! Bienvenido a Veterinaria Patitas Felices. ¿En qué puedo ayudarte hoy?',
        'horario': 'Nuestro horario de atención es de Lunes a Viernes de 8:00 a 20:00 y Sábados de 9:00 a 14:00.',
        'servicios': 'Ofrecemos: consultas generales, vacunas, cirugía, peluquería canina y felina, laboratorio y urgencias 24h.',
        'vacunas': 'Contamos con todas las vacunas necesarias: rabia, séxtuple, óctuple, leptospira y más. ¿Tu mascota necesita alguna vacuna específica?',
        'precio': 'Nuestros precios varían según el servicio. Una consulta general cuesta $25. ¿Te gustaría agendar una cita?',
        'emergencia': 'Para emergencias, llama al teléfono de urgencias: 555-1234. Tenemos servicio 24 horas.',
        'direccion': 'Estamos ubicados en Calle Principal #123, Colonia Centro. ¿Te puedo ayudar con algo más?',
        'telefono': 'Nuestro teléfono es 555-5678. También puedes contactarnos por WhatsApp.',
        'gracias': '¡De nada! Si tienes más preguntas, no dudes en preguntar. ¡Que tu mascota se recupere pronto!'
    }
    
    respuesta = 'No estoy seguro de entender tu pregunta. Puedo ayudarte con horarios, servicios, precios, vacunas, emergencias y más. ¿Qué te gustaría saber?'
    
    for palabra, texto in respuestas.items():
        if palabra in mensaje:
            respuesta = texto
            break
    
    return jsonify({'respuesta': respuesta})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
