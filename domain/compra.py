class Compra:
    def __init__(
        self,
        valor,
        tipo_cliente,
        desconto_vip,
        desconto_adicional,
        valor_minimo,
        limite_desconto_adicional
    ):
        self.valor = valor
        self.tipo_cliente = tipo_cliente
        self.desconto_vip = desconto_vip
        self.desconto_adicional = desconto_adicional
        self.valor_minimo = valor_minimo
        self.limite_desconto_adicional = limite_desconto_adicional

    def validar(self):
        if self.valor is None or self.valor <= 0:
            raise ValueError("Valor da compra inválido")

        if self.tipo_cliente not in ["NORMAL", "VIP"]:
            raise ValueError("Tipo de cliente inválido")

    def calcular_valor_final(self):
        self.validar()

        total = self.valor

        if self.tipo_cliente == "VIP":
            total -= total * self.desconto_vip

        if self.valor > self.limite_desconto_adicional:
            total -= total * self.desconto_adicional

        if total < self.valor_minimo:
            total = self.valor_minimo

        return round(total, 2)