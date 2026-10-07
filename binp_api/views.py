import cv2
import numpy as np
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class UserAccountAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response(
            {
                'id':user.id,
                'username':user.username,
                'email':user.email,
                'first_name':user.firts_name,
                'last_name':user.last_name
            },
            status=status.HTTP_200_OK
        )

class QRScanProccesing(APIView):
    def post(self, request):
        file_obj = request.FILES.get('imagen')
        if not file_obj:
            return Response(
                {"error": "No hay imagen"},
                status=status.HTTP_400_BAD_REQUEST
            )

        file_bytes = np.frombuffer(file_obj.read(), np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        detector = cv2.QRCodeDetector()
        qr_data, bbox, _ = detector.detectAndDecode(image)

        if not qr_data:
            return Response(
                    {"status": "no_qr", "mensaje": "No se detectó un código QR"},
                    status=status.OK
                )

        return Response(
                    {"status": "exito", "qr_data": qr_data},
                    status=status.OK
                )