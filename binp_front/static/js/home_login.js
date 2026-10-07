const accessToken = "{{ access_token }}";
async function consultarAPI() {
    if(!accessToken){
        document.getElementById('api-response').innerText = "No hay token JWT disponible.";
        return;
    }

    const response = await fetch('/api/v1/perfil/', {
        method: 'GET',
        headers: {
            'Autorization': `Bearer ${accessToken}`
        }
    });

    if (response.ok) {
        const data = await response.json();
        document.getElementById('api-response').innerHTML =
            `<p>Respuesta de la API:</strong> Autenticado como ${data.username} (${data.email}) </p>`
    } else {
        document.getElementById('api-response').innerHTML = "Error de autorización de la API"
    }
}

consultarAPI();