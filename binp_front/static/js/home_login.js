    // Las comillas "" son OBLIGATORIAS para que JavaScript lo procese como texto
    const accessToken = "{{ access_token|escapejs }}";

    console.log("Token capturado:", accessToken);

    async function cargarPerfil() {
        if (!accessToken || accessToken === "") {
            console.error("El token está vacío. Debes cerrar sesión y volver a entrar.");
            return;
        }

        const response = await fetch('/api/v1/perfil/', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${accessToken}`
            }
        });

        if (response.ok) {
            const data = await response.json();
            console.log("Perfil cargado exitosamente:", data);
        } else {
            console.error("Error al autenticar en la API. Código:", response.status);
        }
    }

    cargarPerfil();