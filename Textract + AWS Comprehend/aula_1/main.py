import boto3
from botocore.exceptions import EndpointConnectionError

# Inicializando o cliente Textract
textract = boto3.client('textract')

try:
    # Analisando o documento
    response = textract.analyze_document(
        Document={
            'S3Object': {
                'Bucket': 'curso-fiap-ia',
                'Name': 'relatorio_investimentos.pdf'
            }
        },
        FeatureTypes=['TABLES', 'FORMS']
    )
    # Processamento da resposta
    def get_text_from_blocks(blocks):
        lines = [block['Text'] for block in blocks if block['BlockType'] == 'LINE']
        return '\n'.join(lines)

    # Extraindo o texto dos blocos
    text=get_text_from_blocks(response['Blocks'])

    # Exibindo o texto 
    print(text)

    # Salvando o texto extraído em um arquivo
    with open('texto_extraido.txt', 'w') as file:
        file.write(text)

    print("Analise concluida e texto extraido com sucesso")

except EndpointConnectionError as e:
    print(f"Erro de conexão: {e}")
    print("Verifique sua conexão com a internet e as configurações do AWS CLI.")

except Exception as e:
    print(f"Ocorreu um erro: {e}")