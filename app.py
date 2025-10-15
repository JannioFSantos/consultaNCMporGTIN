from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

# URLs da API do eanpictures.com.br
API_BASE_URL = "http://www.eanpictures.com.br:9000/api"

@app.route('/')
def index():
    """Página principal da aplicação"""
    return render_template('index.html')

@app.route('/api/consultar/<gtin>')
def consultar_gtin(gtin):
    """API para consultar dados do GTIN"""
    try:
        # Validar GTIN
        if not gtin or not gtin.isdigit() or len(gtin) not in [8, 12, 13, 14]:
            return jsonify({
                'success': False,
                'error': 'GTIN deve conter apenas números e ter 8, 12, 13 ou 14 dígitos'
            }), 400

        # Consultar dados completos via API /desc
        desc_url = f"{API_BASE_URL}/desc/{gtin}"
        response_desc = requests.get(desc_url, timeout=10)
        
        if response_desc.status_code != 200:
            return jsonify({
                'success': False,
                'error': f'Produto não encontrado (código: {response_desc.status_code})'
            }), 404

        dados = response_desc.json()
        
        # Consultar descrição simples via API /descricao
        descricao_url = f"{API_BASE_URL}/descricao/{gtin}"
        response_descricao = requests.get(descricao_url, timeout=10)
        
        if response_descricao.status_code == 200:
            descricao_simples = response_descricao.text.strip()
        else:
            descricao_simples = dados.get('Nome', dados.get('descricao', 'Descrição não disponível'))

        # URL direta da foto do produto
        url_foto = f"{API_BASE_URL}/gtin/{gtin}"

        return jsonify({
            'success': True,
            'gtin': gtin,
            'dados': dados,
            'descricao_simples': descricao_simples,
            'url_foto': url_foto,
            'ncm': dados.get('Ncm', 'Não informado'),
            'cest': dados.get('Cest_Codigo', 'Não informado'),
            'marca': dados.get('Marca', 'Não informado'),
            'embalagem': dados.get('Embalagem', 'Não informado')
        })

    except requests.exceptions.Timeout:
        return jsonify({
            'success': False,
            'error': 'Timeout na consulta da API'
        }), 504
    except requests.exceptions.RequestException as e:
        return jsonify({
            'success': False,
            'error': f'Erro de conexão: {str(e)}'
        }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Erro interno: {str(e)}'
        }), 500

@app.route('/api/descricao/<gtin>')
def obter_descricao(gtin):
    """API para obter apenas a descrição do produto"""
    try:
        descricao_url = f"{API_BASE_URL}/descricao/{gtin}"
        response = requests.get(descricao_url, timeout=10)
        
        if response.status_code == 200:
            return jsonify({
                'success': True,
                'descricao': response.text
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Descrição não encontrada'
            }), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/foto/<gtin>')
def obter_foto(gtin):
    """API para obter URL da foto do produto"""
    try:
        foto_url = f"{API_BASE_URL}/gtin/{gtin}"
        response = requests.get(foto_url, timeout=10)
        
        if response.status_code == 200:
            return jsonify({
                'success': True,
                'url_foto': response.text
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Foto não encontrada'
            }), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
