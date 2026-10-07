function GetAndProcess() {
    const context = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);

    canvas.toBlob(blob => {
        const formData = new FormData();
        formData.append('imagen', blob, 'escaneo.jpg');

        fetch('/api/v1/procesar-qr/', {
            method: 'POST',
            headers: {
                'X-CSFRToken':'{{ csrf_token }}'
            },
            body: formData
        })
        .then(res => res.json())
        .then(data => alert("Respuesta de API: "+JSON.stringify(data)))
        .catch(err => console.error("Error:", err));
    }, 'image/jpeg');
}