# Importa a biblioteca para fazer requisições HTTP
import requests

# Mude a URL para buscar a cotação do Euro (EUR) para o Real (BRL)
URL_API = "https://economia.awesomeapi.com.br/json/last/EUR-BRL"
# Chave que a API usa para o Euro (EUR-BRL vira 'EURBRL')
CODIGO_MOEDA = 'EURBRL'

print("Iniciando a consulta da cotação...")

# ----------------------------------------------------
# Bloco TRY principal: Trata erros de CONEXÃO
try:
 
    resposta = requests.get(URL_API)

    # Bloco IF: Verifica se a requisição foi bem-sucedida (Status 200)
    
    if resposta.status_code == 200:
        print("Dados recebidos com sucesso!")
        
        # O processamento dos dados 
        dados_cotacao = resposta.json()
        detalhes_moeda = dados_cotacao[CODIGO_MOEDA] 
        cotacao_dolar_str = detalhes_moeda['bid']
        data_cotacao = detalhes_moeda['create_date']
        
        # Bloco TRY secundário: Trata erros de VALOR/CONVERSÃO
       
        try: 
           
            cotacao_dolar = float(cotacao_dolar_str)
            
        
        except ValueError:
            
            print("====================================")
            print("🚨 ERRO de processamento:")
            print(f"O valor '{cotacao_dolar_str}' recebido não é um número válido.")
            exit() 
            
        # mensagem impressa
        print("====================================")
        print(f"💰 Cotação do Euro (EUR) para o Real (BRL)")
        print(f"Data/Hora: {data_cotacao}")
        print(f"Valor de Venda (BID): R$ {cotacao_dolar:.4f}")
        print("====================================")

    # Bloco ELSE: Se o status não for 200 (ex: 404, 500)
    else:
  
        print(f"Falha na requisição. Código de status: {resposta.status_code}")
        exit() 

# Bloco EXCEPT principal: Trata erros de CONEXÃO (sem internet)

except requests.exceptions.RequestException as e:

    print(f"Erro de conexão: {e}")
    exit()
# ----------------------------------------------------