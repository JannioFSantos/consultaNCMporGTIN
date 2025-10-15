# Consulta GTIN - Python Flask

Aplicação web para consulta de dados de produtos através do código GTIN (Global Trade Item Number).

## 📋 Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Como executar

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Executar a aplicação
```bash
python app.py
```

### 3. Acessar a aplicação
Abra o navegador e acesse:
```
http://localhost:5000
```

## 📁 Estrutura do projeto

```
consulta-gtin/
├── app.py              # Aplicação principal Flask
├── requirements.txt    # Dependências do projeto
├── templates/
│   └── index.html     # Interface web
└── README.md          # Este arquivo
```

## 🔧 Funcionalidades

- Consulta de dados de produtos por GTIN
- Exibição de NCM, CEST, marca e embalagem
- Visualização de foto do produto
- Interface web responsiva

## 📞 API Endpoints

- `GET /` - Página principal
- `GET /api/consultar/<gtin>` - Consulta completa do produto
- `GET /api/descricao/<gtin>` - Apenas descrição
- `GET /api/foto/<gtin>` - URL da foto

## 💡 Exemplo de uso

Digite um código GTIN válido (8, 12, 13 ou 14 dígitos) no campo de busca e clique em "Consultar GTIN".

**Exemplo:** `7896098900109`
# consultaNCMporGTIN
