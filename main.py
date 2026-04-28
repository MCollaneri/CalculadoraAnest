from calculos import Calculadora

def executar():
    print("\n--- Iniciando Protocolo Anestésico ---")
    tabela = Calculadora.obter_tabela_doses()
    
    try:
        nome_paciente = input("Nome do paciente (ex: Balder): ")
        especie = input(f"Espécie de {nome_paciente} (cao/gato): ").strip().lower()
        
        if especie not in ["cao", "gato"]:
            print("Erro: Espécie inválida. Digite 'cao' ou 'gato'.")
            return

        peso = float(input(f"Peso de {nome_paciente} em kg: "))

        print("\nSelecione a medicação desejada:")
        # Organiza a lista de remédios em ordem alfabética para facilitar a leitura
        opcoes = sorted(list(tabela.keys())) 
        for i, f in enumerate(opcoes, 1):
            print(f"{i}. {f.capitalize()}")
        
        escolha = int(input("\nDigite o número da opção: "))
        farmaco_escolhido = opcoes[escolha - 1]

        resultado_mg, resultado_ml = Calculadora.calcular_dose(especie, peso, farmaco_escolhido)
        
        if isinstance(resultado_mg, float):
            print(f"\n" + "="*30)
            print(f"RESUMO DO PROTOCOLO: {nome_paciente.upper()}")
            print(f"Espécie: {especie.capitalize()}")
            print(f"Peso: {peso} kg")
            print(f"Fármaco: {farmaco_escolhido.capitalize()}")
            print("-" * 30)
            print(f"Dose Total: {resultado_mg} mg")
            print(f"Volume a Aplicar: {resultado_ml} ml")
            print("="*30)
        else:
            # Aqui ele exibe o alerta de segurança (como o do Buscofin para gatos)
            print(f"\n>>> {resultado_ml}")

    except (ValueError, IndexError):
        print("\nErro: Entrada inválida. Certifique-se de usar números para peso e opções.")

if __name__ == "__main__":
    print("="*40)
    print("SISTEMA VETERINÁRIO INICIADO")
    print("Aguardando comando de voz...")
    print("="*40)
    
    while True:
        comando = input("\nO que deseja fazer? ").strip().lower()
        
        if comando == "tenho um novo paciente":
            executar()
        elif comando in ["sair", "exit", "quit", "encerrar"]:
            print("Desligando o sistema. Até logo!")
            break
        else:
            print("Comando não reconhecido.")
            print("Dica: Digite 'tenho um novo paciente' para começar ou 'sair' para fechar.")
            