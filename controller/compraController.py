class CompraController:
    def __init__(self, use_case):
        self.use_case = use_case

    def calcular_compra(self, request):
        try:
            valor = request.get("valor")
            tipo_cliente = request.get("tipo_cliente")

            resultado = self.use_case.executar(valor, tipo_cliente)

            return {
                **resultado,
                "status_code": 200
            }

        except ValueError as e:
            return {
                "erro": str(e),
                "status_code": 400
            }

        except Exception as e:
            return {
                "erro": f"Erro interno: {str(e)}",
                "status_code": 500
            }