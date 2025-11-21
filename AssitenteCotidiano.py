import json
import os
import time

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False


DIRETORIO_SCRIPT = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_BD = os.path.join(DIRETORIO_SCRIPT, "filmes.json")
VALOR_KWH = 0.85  # Valor fixo conforme enunciado

# --- FUNCIONALIDADE 1: CALCULADORA DE ENERGIA ---
def calcular_consumo_energia():
    print("\n--- 💡 Cálculo de Consumo de Energia ---")
    try:
        potencia_watts = float(input("Digite a potência do equipamento (Watts): "))
        horas_uso = float(input("Tempo de uso diário (horas): "))
        dias_uso = int(input("Número de dias de uso no mês: "))

        # Cálculo: (Potência * Horas * Dias) / 1000 para ter em kWh
        consumo_mensal_kwh = (potencia_watts * horas_uso * dias_uso) / 1000
        custo_estimado = consumo_mensal_kwh * VALOR_KWH

        print(f"\n📊 Resultados:")
        print(f"Consumo Mensal: {consumo_mensal_kwh:.2f} kWh")
        print(f"Custo Estimado: R$ {custo_estimado:.2f}")

        # Dicas baseadas no consumo (Estrutura de decisão if/else)
        if consumo_mensal_kwh > 100:
            print("⚠️  Atenção: O consumo deste aparelho é alto!")
            print("Dica: Considere reduzir o tempo de uso ou trocar por um modelo mais eficiente (Selo Procel A).")
        elif consumo_mensal_kwh > 50:
            print("ℹ️  Consumo moderado. Fique atento aos horários de pico.")
        else:
            print("✅ Consumo baixo. Continue assim!")
            
    except ValueError:
        print("❌ Erro: Por favor, digite apenas números.")
    
    input("\nPressione Enter para voltar...")

# --- FUNCIONALIDADE 2: CONVERSOR DE TEMPERATURA ---
def converter_celsius_fahrenheit(c):
    return (c * 1.8) + 32

def converter_fahrenheit_celsius(f):
    return (f - 32) / 1.8

def converter_celsius_kelvin(c):
    return c + 273.15

def converter_kelvin_celsius(k):
    return k - 273.15

def menu_temperatura():
    while True:
        print("\n--- 🌡️ Conversor de Temperatura ---")
        print("1. Celsius para Fahrenheit")
        print("2. Fahrenheit para Celsius")
        print("3. Celsius para Kelvin")
        print("4. Kelvin para Celsius")
        print("0. Voltar")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            break

        try:
            if opcao == '1':
                val = float(input("Digite a temperatura em Celsius: "))
                res = converter_celsius_fahrenheit(val)
                print(f"Resultado: {val}°C = {res:.2f}°F")
            elif opcao == '2':
                val = float(input("Digite a temperatura em Fahrenheit: "))
                res = converter_fahrenheit_celsius(val)
                print(f"Resultado: {val}°F = {res:.2f}°C")
            elif opcao == '3':
                val = float(input("Digite a temperatura em Celsius: "))
                res = converter_celsius_kelvin(val)
                print(f"Resultado: {val}°C = {res:.2f}K")
            elif opcao == '4':
                val = float(input("Digite a temperatura em Kelvin: "))
                res = converter_kelvin_celsius(val)
                print(f"Resultado: {val}K = {res:.2f}°C")
            else:
                print("Opção inválida.")
        except ValueError:
            print("❌ Erro: Digite um valor numérico válido.")
        
        input("\nPressione Enter para continuar...")

# --- FUNCIONALIDADE 3: AGENDA DE FILMES (JSON + API) ---
def carregar_dados():
    if os.path.exists(ARQUIVO_BD):
        try:
            with open(ARQUIVO_BD, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def salvar_dados(lista_filmes):
    try:
        with open(ARQUIVO_BD, 'w', encoding='utf-8') as f:
            json.dump(lista_filmes, f, indent=4, ensure_ascii=False)
        print("💾 Dados salvos com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar: {e}")

def buscar_filme_api(nome_filme):
    
    if not REQUESTS_AVAILABLE:
        print("⚠️ Biblioteca 'requests' não instalada. Instale com: pip install requests")
        return None

    API_KEY = "a98b0119"
    url = f"http://www.omdbapi.com/?t={nome_filme}&apikey={API_KEY}"

    try:
        response = requests.get(url)
        dados = response.json()
        if dados.get('Response') == 'True':
            return {
                "nome": dados.get('Title'),
                "genero": dados.get('Genre'),
                "ano": dados.get('Year')
            }
        else:
            print("Filme não encontrado na API.")
            return None
    except Exception as e:
        print(f"Erro na conexão com a API: {e}")
        return None

def menu_filmes():
    filmes = carregar_dados()

    while True:
        print("\n--- 🎬 Agenda de Filmes ---")
        print("1. Adicionar Filme Manualmente")
        print("2. Adicionar Filme via Busca Automática (API)")
        print("3. Listar Filmes")
        print("0. Voltar")
        
        opcao = input("Opção: ")

        if opcao == '0':
            break
        
        elif opcao == '1':
            nome = input("Nome do filme: ")
            genero = input("Gênero: ")
            ano = input("Ano: ")
            filmes.append({"nome": nome, "genero": genero, "ano": ano})
            salvar_dados(filmes)
            print("✅ Filme adicionado!")

        elif opcao == '2':
            if not REQUESTS_AVAILABLE:
                print("❌ Funcionalidade indisponível (instale a biblioteca 'requests').")
                continue
            
            busca = input("Digite o nome do filme para buscar (em inglês funciona melhor): ")
            print("Buscando...")
            resultado = buscar_filme_api(busca)
            
            if resultado:
                print(f"\nEncontrado: {resultado['nome']} ({resultado['ano']}) - {resultado['genero']}")
                confirmar = input("Deseja adicionar este filme? (s/n): ").lower()
                if confirmar == 's':
                    filmes.append(resultado)
                    salvar_dados(filmes)
                    print("✅ Filme adicionado via API!")
            else:
                print("Tente adicionar manualmente na opção 1.")

        elif opcao == '3':
            print("\n--- Lista de Filmes Salvos ---")
            if not filmes:
                print("Nenhum filme cadastrado.")
            else:
                for i, f in enumerate(filmes, 1):
                    print(f"{i}. {f['nome']} | Ano: {f['ano']} | Gênero: {f['genero']}")
            input("Pressione Enter...")

# --- MENU PRINCIPAL ---
def main():
    print("🤖 Bem-vindo ao Assistente 'Soluções Inteligentes'")
    
    while True:
        print("\n" + "="*30)
        print("       MENU PRINCIPAL       ")
        print("="*30)
        print("1. 💡 Calculadora de Energia")
        print("2. 🌡️ Conversor de Temperatura")
        print("3. 🎬 Agenda de Filmes")
        print("0. Sair")
        
        escolha = input("\nEscolha uma opção: ")

        if escolha == '1':
            calcular_consumo_energia()
        elif escolha == '2':
            menu_temperatura()
        elif escolha == '3':
            menu_filmes()
        elif escolha == '0':
            print("Encerrando o assistente. Até logo! 👋")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()