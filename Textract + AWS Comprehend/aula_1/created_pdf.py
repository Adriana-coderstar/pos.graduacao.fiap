from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import boto3

# Função para criar um PDF detalhado sobre investimentos
def create_investment_pdf(file_path):
    c = canvas.Canvas(file_path, pagesize=letter)

    # Adicionando Título do PDF
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "Relatório de Investimentos")

    # Adicionando Detalhes dos investimentos
    c.setFont("Helvetica", 12)

    investments = [
       {
           "Investidor": "João Silva", 
           "Tipo": "Ações", 
           "Valor": "R$ 10.000", 
           "Data": "01/01/2024"
        },
        {
           "Investidor": "Maria Oliveira", 
           "Tipo": "Fundos Imobiliários", 
           "Valor": "R$ 20.000", 
           "Data": "15/02/2024"
        },
        {
           "Investidor": "Carlos Pereira", 
           "Tipo": "Tesouro Direto", 
           "Valor": "R$ 5.000", 
           "Data": "10/03/2024"
        }
    ]

    y = 720
    for investment in investments:
        c.drawString(100, y, f"Investidor: {investment['Investidor']}")
        c.drawString(100, y - 15, f"Tipo: {investment['Tipo']}")
        c.drawString(100, y - 30, f"Valor: {investment['Valor']}")
        c.drawString(100, y - 45, f"Data: {investment['Data']}")

        y -= 75 #Mover para a próxima linha

    c.save()


if __name__ == "__main__":
    # Caminho do arquivo PDF
    pdf_file_path = "relatorio_investimentos.pdf"

    # Criando o PDF
    create_investment_pdf(pdf_file_path)

    # Configurando o cliente S3
    s3 = boto3.client("s3")
    bucket_name = "curso-fiap-ia"
    object_name = "relatorio_investimentos.pdf"

    # Carregando o PDF para o S3
    s3.upload_file(pdf_file_path, bucket_name, object_name)
    print(f"PDF {pdf_file_path} carregado com sucesso para s3://{bucket_name}/{object_name}")