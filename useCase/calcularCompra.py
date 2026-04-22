from domain.compra import Compra

class CalcularCompra:
    def __init__(self, repository):
        self.repository = repository

    def executar(self, valor, tipo_cliente):
        configuracoes = self.repository.buscar_configuracoes()

        compra = Compra(
            valor=valor,
            tipo_cliente=tipo_cliente,
            desconto_vip=configuracoes["desconto_vip"],
            desconto_adicional=configuracoes["desconto_adicional"],
            valor_minimo=configuracoes["valor_minimo"],
            limite_desconto_adicional=configuracoes["limite_desconto_adicional"]
        )

        valor_final = compra.calcular_valor_final()

        return {
            "valor_original": valor,
            "tipo_cliente": tipo_cliente,
            "valor_final": valor_final
        }