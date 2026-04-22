class CompraRepository:
    def buscar_configuracoes(self):
        return {
            "desconto_vip": 0.10,
            "desconto_adicional": 0.05,
            "valor_minimo": 10.0,
            "limite_desconto_adicional": 100.0
        }