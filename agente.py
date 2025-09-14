import psycopg2
import openai
from openai import OpenAI, chat


# Configurações da conexão com PostgreSQL
conn = psycopg2.connect(
   host="localhost",
   database="VendaCerta",
   user="postgres",
   password="ceub123456"
)
cursor = conn.cursor()
print("Conexão bem-sucedida.")


client = OpenAI(api_key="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")


def perguntar_ao_banco(pergunta):
   if 'produto mais vendido' in pergunta:
       cursor.execute("SELECT * FROM top_3_produtos_mais_vendidos();")
       resultados = cursor.fetchall()
       print("\nProdutos mais vendidos:")
       for nome_produto, total_vendido in resultados:
           print(f"{nome_produto} - {total_vendido} unidades")


       print("\nAnálise da IA:")
       prompt_mais_vendido = f"Você é um agente especialista em analisar dados de produtos mais vendidos, você deve analisar os dados da seguinte lista dos produtos mais vendidos {resultados}. Análise de forma simples e resumida, sem textos longo, de forma curta"
       completion = client.chat.completions.create(
           model="gpt-5",
           messages=[
               {"role": "developer", "content": f"{prompt_mais_vendido}"}
           ]
       )


       print(completion.choices[0].message.content)




   elif 'estoque' in pergunta:
       cursor.execute("SELECT * FROM situacao_estoque();")
       resultados = cursor.fetchall()
       print("\nEstoque atual:")
       for nome_produto, quantidade in resultados:
           print(f"{nome_produto} - {quantidade} unidades em estoque")


       print("\nAnálise da IA: ")
       prompt_estoque= f"Você é um agente especialista em analisar dados do estoque de uma empresa, você deve analisar os dados da seguinte lista do estoque {resultados}. Análise de forma simples e resumida, sem textos longo, de forma curta"
       completion = client.chat.completions.create(
           model="gpt-5",
           messages=[
               {"role": "developer", "content": f"{prompt_estoque}"}
           ]
       )


       print(completion.choices[0].message.content)


   elif 'melhor cliente' in pergunta:
       cursor.execute("SELECT * FROM top_3_melhores_clientes();")
       resultados = cursor.fetchall()
       print("\nMelhores clientes:")
       for nome_cliente, total_gasto in resultados:
           print(f"{nome_cliente} - R$ {total_gasto:.2f}")


       print("\nAnálise da IA: ")
       prompt_clientes = f"Você é um agente especialista em analisar dados dos melhores clientes de uma empresa, você deve analisar os dados da seguinte lista de clientes{resultados}. Análise de forma simples e resumida, sem textos longo, de forma curta"
       completion = client.chat.completions.create(
           model="gpt-5",
           messages=[
               {"role": "developer", "content": f"{prompt_clientes}"}
           ]
       )


       print(completion.choices[0].message.content)


   else:
       print("\nDesculpe, não entendi sua pergunta.")
       print("Tente perguntar sobre: 'produto mais vendido', 'estoque', ou 'melhor cliente'.")




# Loop interativo para simular o agente
while True:
   pergunta = input("\nFaça uma pergunta ou digite 'sair': ").lower()
   if pergunta == 'sair':
       break
   perguntar_ao_banco(pergunta)


# Encerrar conexão
cursor.close()
conn.close()

