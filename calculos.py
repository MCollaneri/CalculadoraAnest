class Calculadora:
    @staticmethod
    def obter_tabela_doses():
        return {
            "acepromazina": {
                "cao": {"dose": 0.02, "conc": 2},
                "gato": {"dose": 0.05, "conc": 2}
            },
            "metadona": {
                "cao": {"dose": 0.2, "conc": 10},
                "gato": {"dose": 0.2, "conc": 10}
            },
            "propofol": {
                "cao": {"dose": 5.0, "conc": 10},
                "gato": {"dose": 5.0, "conc": 10}
            },
            "fentanil": {
                "cao": {"dose": 0.005, "conc": 0.05},
                "gato": {"dose": 0.002, "conc": 0.05}
            },
            "lidocaina": {
                "cao": {"dose": 5.0, "conc": 20},
                "gato": {"dose": 5.0, "conc": 20}
            },
            "morfina": {
                "cao": {"dose": 0.3, "conc": 10},
                "gato": {"dose": 0.3, "conc": 10}
            },
            "quetamina": {
                "cao": {"dose": 0.5, "conc": 100}, # Usei 0.5mg/kg e conc 50mg/ml
                "gato": {"dose": 0.5, "conc": 100}
            },
            "dipirona": {
                "cao": {"dose": 25.0, "conc": 500},
                "gato": {"dose": 25.0, "conc": 500}
            },
            "buscofin": {
                "cao": {"dose": 25.0, "conc": 500},
                "gato": None  # Marcado como None para indicar proibição
            },
            "efedrina": {
                "cao": {"dose": 0.1, "conc": 50},
                "gato": {"dose": 0.1, "conc": 50}
            },
            "dexametasona": {
                "cao": {"dose": 0.07, "conc": 2},
                "gato": {"dose": 0.14, "conc": 2}
            }
        }

    @staticmethod
    def calcular_dose(especie, peso, farmaco):
        tabela = Calculadora.obter_tabela_doses()
        
        try:
            config = tabela[farmaco][especie]
            
            # Validação de segurança (ex: Buscofin para gatos)
            if config is None:
                return None, f"ALERTA: {farmaco.capitalize()} não deve ser usado em gatos!"
            
            mg_total = peso * config["dose"]
            ml_total = mg_total / config["conc"]
            return round(mg_total, 3), round(ml_total, 4)
        except KeyError:
            return None, "Erro: Configuração não encontrada."