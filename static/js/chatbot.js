document.addEventListener('DOMContentLoaded', function() {
    const contactoForm = document.getElementById('contactoForm');
    const chatInput = document.getElementById('chatInput');
    const sendBtn = document.getElementById('sendBtn');
    const chatMessages = document.getElementById('chatMessages');

    function agregarMensaje(texto, tipo) {
        const mensajeDiv = document.createElement('div');
        mensajeDiv.className = `message ${tipo}-message`;
        mensajeDiv.innerHTML = `<p>${texto}</p>`;
        chatMessages.appendChild(mensajeDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    window.enviarSugerencia = function(texto) {
        chatInput.value = texto;
        enviarMensaje();
    };

    function enviarMensaje() {
        const mensaje = chatInput.value.trim();
        if (!mensaje) return;

        agregarMensaje(mensaje, 'user');
        chatInput.value = '';

        fetch('/api/chatbot', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ mensaje: mensaje })
        })
        .then(response => response.json())
        .then(data => {
            setTimeout(() => {
                agregarMensaje(data.respuesta, 'bot');
            }, 500);
        })
        .catch(error => {
            agregarMensaje('Lo siento, hubo un error. Intenta de nuevo.', 'bot');
        });
    }

    sendBtn.addEventListener('click', enviarMensaje);
    chatInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            enviarMensaje();
        }
    });

    function mostrarNotificacion(mensaje, tipo) {
        const notification = document.createElement('div');
        notification.id = 'notification';
        notification.className = tipo;
        notification.textContent = mensaje;
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 3000);
    }

    contactoForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const formData = {
            nombre: document.getElementById('nombre').value,
            email: document.getElementById('email').value,
            telefono: document.getElementById('telefono').value,
            mensaje: document.getElementById('mensaje').value
        };

        fetch('/api/contacto', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                mostrarNotificacion(data.message, 'success');
                contactoForm.reset();
            } else {
                mostrarNotificacion(data.message, 'error');
            }
        })
        .catch(error => {
            mostrarNotificacion('Error al enviar el mensaje. Intenta de nuevo.', 'error');
        });
    });
});
