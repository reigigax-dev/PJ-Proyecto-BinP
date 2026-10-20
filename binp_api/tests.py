"""
EJEMPLO DE COMO REALIZAR PRUEBAS CON TEST.PY

from django.urls import reverse
from .models import User, Product
from rest_framework import status
from rest_framework.test import APITestCase



class ProductAPITestCase(APITestCase):
    def setUp(self):
        self.admin_user = User.objects.create_superuser(username='superadmin', password='superadminpass')
        self.normal_user = User.objects.create_user(username='normaluser', password='normalpass')
        self.product = Product.objects.create(
            name = "Test Product",
            description = "Test Description",
            price = 9.99,
            stock = 10
        )
        self.url = reverse('product-detail', kwargs={'product_id': self.product.pk})

    def test_get_product(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], self.product.name)

    # Test de acciones realizadas por un usuario sin permisos de administrador
    def test_unauthorized_update_product(self):
            data = {'name': 'Update Product'}
            response = self.client.put(self.url, data)
            self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_unauthorized_delete_product(self):
            response = self.client.delete(self.url)
            self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_only_admin_can_delete_products(self):
        self.client.login(username='normaluser', password='normalpass')
        response = self.client.delete(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertTrue(Product.objects.filter(pk=self.product.pk).exists())

        self.client.login(username='superadmin', password='superadminpass')
        response = self.client.delete(self.url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Product.objects.filter(pk=self.product.pk).exists())
"""