# 📊 ETL-Netflix-Dataset

> Projeto de simulação de pipeline de dados utilizando ETL (Extract, Transform, Load) com múltiplas fontes em Excel.

---

## 🚀 Tecnologias utilizadas

- Python  
- Pandas  
- OpenPyXL  
- XlsxWriter  

---

## 📁 Estrutura do projeto

```bash
data/
│
├── raw/        # Dados brutos (arquivos originais)
├── ready/      # Dados tratados e prontos para uso
│
main.py         # Script principal do ETL
````

---

## ⚙️ Como executar

````bash
# Criar ambiente virtual
python -m venv venv

# Ativar o ambiente
# Windows:
venv\Scripts\activate

# Instalar dependências
pip install pandas openpyxl xlsxwriter

# Executar o projeto
python main.py
````

---

## ⚙️ Funcionamento

> O processo de ETL foi implementado em um único script (main.py) e executado dentro de um ambiente virtual.


- 🔹 Extract

Os dados são lidos a partir da pasta data/raw, contendo arquivos Excel de diferentes países.


- 🔹 Transform

Durante a transformação, foram realizadas diversas etapas, como:

Criação da coluna "campanha" a partir da extração de informações contidas em links
Adição de uma coluna com o nome do arquivo de origem
Inclusão de uma coluna indicando o país dos dados
Padronização e organização das informações
Consolidação de múltiplos arquivos em um único dataset


- 🔹 Load

Após o tratamento, os dados são salvos na pasta data/ready como um novo arquivo Excel estruturado e pronto para análise.

---

## 📈 Resultados

- Geração de um dataset unificado e enriquecido
- Melhoria na organização e padronização dos dados
- Estrutura pronta para análises futuras ou integração com outras ferramentas
