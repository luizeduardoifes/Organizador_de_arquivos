import os
import shutil

# Caminho da pasta a ser organizada
pasta = os.path.dirname(os.path.abspath(__file__))

# Cria um dicionário para mapear extensões para pastas
extensoes_para_pastas = {
    'imagens': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'documentos': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'musicas': ['.mp3', '.wav', '.aac', '.ogg'],
    'videos': ['.mp4', '.avi', '.mov', '.wmv', '.mkv'],
    'compactados': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'executaveis': ['.exe', '.msi', '.bat', '.sh']
}

def obter_pasta_para_extensao(ext):
    for pasta, extensoes in extensoes_para_pastas.items():
        if ext.lower() in extensoes:
            return pasta
    return 'outros'

def organizar_arquivos():
    for item in os.listdir(pasta):
        caminho_item = os.path.join(pasta, item)
        if os.path.isfile(caminho_item):
            _, ext = os.path.splitext(item)
            destino = obter_pasta_para_extensao(ext)
            pasta_destino = os.path.join(pasta, destino)
            if not os.path.exists(pasta_destino):
                os.makedirs(pasta_destino)
            shutil.move(caminho_item, os.path.join(pasta_destino, item))

if __name__ == "__main__":
    organizar_arquivos()
    print("Arquivos organizados com sucesso!")