# 1. IMPORTAÇÕES DE BIBLIOTECAS
# ==============================================================================

# Importa o módulo principal do Dash, essencial para criar a aplicação web.
import dash

# Importa componentes HTML (Div, H1, etc.) e o Core Components (dcc - Graph, Dropdown, etc.) do Dash.
from dash import html, dcc

# Importa plotly.express, uma biblioteca de alto nível para criar gráficos facilmente.
import plotly.express as px

# Importa pandas, fundamental para manipulação e estruturação de dados (DataFrames).
import pandas as pd

# ==============================================================================
# 2. INICIALIZAÇÃO DO APLICATIVO DASH
# ==============================================================================

# Cria uma instância da aplicação Dash.
# O argumento __name__ ajuda o Dash a localizar recursos estáticos e o módulo.
app = dash.Dash(__name__)

# ==============================================================================
# 3. PREPARAÇÃO E MANIPULAÇÃO DE DADOS (PANDAS)
# ==============================================================================

# Cria um DataFrame do pandas (df). Um DataFrame é como uma planilha ou tabela.
# Todas as listas (colunas) devem ter o mesmo número de elementos.
df = pd.DataFrame({
    # Coluna de categorias (eixo X do gráfico)
    "Frutas": ["Maças", "Laranjas", "Bananas", "Morangos", "Uvas", "Peras"],

    # Coluna de valores (eixo Y do gráfico).
    "Quantidades": [10, 20, 30, 40, 50, 60],

    # Coluna usada para diferenciar as barras (cor)
    "Cidades": ["SP", "RJ", "SP", "DF", "MG", "RS"]
})

# ==============================================================================
# 4. CRIAÇÃO DA VISUALIZAÇÃO (PLOTLY)
# ==============================================================================

# Cria um gráfico de barras (px.bar) usando os dados do DataFrame 'df'.
fig = px.bar(
    df,  # O DataFrame a ser usado
    x="Frutas",  # Define o eixo X (categorias)
    y="Quantidades",  # Define o eixo Y (valores)
    color="Cidades"  # Define a cor de cada barra com base na coluna "Cidades"
)

# ==============================================================================
# 5. DEFINIÇÃO DO LAYOUT DA APLICAÇÃO
# ==============================================================================

# O layout define a estrutura visual da sua página web.
# É composto por uma hierarquia de componentes HTML e Dash Core Components.
app.layout = html.Div(

    # 'id' é um identificador único, crucial para interações futuras (Callbacks)
    id="div1",

    # 'children' é uma lista (array) de componentes aninhados dentro do 'html.Div' pai.
    children=[

        # Componente de Título (H1)
        html.H1(
            "Hello Dash!",  # Texto exibido no título principal
            id="h1"  # ID para este componente
        ),

        # Componente de Parágrafo/Div simples
        html.Div("Dash: Um framework web para Python"),

        # Componente do Dash Core Components (dcc.Graph) para exibir o gráfico Plotly.
        dcc.Graph(
            figure=fig,  # Passa a variável 'fig' (o gráfico de barras criado acima) para ser exibida.
            id="graph"  # ID para o componente do gráfico
        )

    ]
)

# ==============================================================================
# 6. INICIALIZAÇÃO DO SERVIDOR (PONTO DE ENTRADA)
# ==============================================================================

# Garante que o servidor só será executado quando o script for iniciado diretamente.
if __name__ == '__main__':
    # Roda o servidor web do Dash.
    # O modo 'debug=True' permite que o código seja recarregado automaticamente ao salvar.
    app.run(debug=True)
