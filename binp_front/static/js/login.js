document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const response = await fetch('/api/v1/token/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            username: document.getElementById('username').value,
            password: document.getElementById('password').value
        })
    });

    if (response.ok) {
        const data = await response.json();
        localStorage.setItem('access_token', data.access);
        localStorage.setItem('refresh_token', data.refresh);

        window.location.href = '/home/'
    } else {
        alert('Credenciales incorrectas')
    }
});