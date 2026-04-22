from controller.compraController import CompraController
from repository.compraRepository import CompraRepository
from useCase.calcularCompra import CalcularCompra


repository = CompraRepository()
use_case = CalcularCompra(repository)
controller = CompraController(use_case)


request = {
    "valor": 150,
    "tipo_cliente": "VIP"
}

response = controller.calcular_compra(request)
print(response)