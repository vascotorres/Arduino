# CamXploit Audit 2.0

Substitui o antigo lançador externo por um inventário defensivo offline de câmaras próprias. Não clona nem executa o projeto externo anterior. Não efetua scans, pedidos de rede, autenticação, deteção de vulnerabilidades ou acesso a imagens.

## Utilização
Abra [CamXploit_Audit.ipynb](CamXploit_Audit.ipynb) em Jupyter local ou Colab. Execute as duas células de código com o exemplo fictício. Não é necessário instalar dependências adicionais. Para dados reais, prefira Jupyter local offline, sem Google Drive montado e com pseudónimos; a plataforma Colab em si é um serviço online. Apague os resultados do notebook antes de o guardar ou partilhar.

O exemplo [exemplos/cameras_demo.json](exemplos/cameras_demo.json) pode ser copiado para a variável INVENTARIO_JSON. Os quatro indicadores aceitam true, false ou null (desconhecido). Nunca inclua palavras-passe, endereços de rede, URLs privadas ou outros dados pessoais. O estado "Sem alertas declarados" não comprova segurança.

## Teste local
A partir da pasta CamXploit: `python -m unittest discover -s tests -v`. Os testes leem apenas o notebook e dados fictícios; não executam o lançador anterior nem usam rede.

## Migração
O antigo notebook da raiz foi substituído por um apontador inerte. O código histórico permanece no Git. Não execute versões antigas. A dependência externa foi removida em vez de ser fixada numa revisão não auditada. Esta versão não depende dela.
