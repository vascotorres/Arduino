# Segurança

- O projeto é declarativo e offline por desenho; não realiza pedidos de rede, instalações ou operações sobre dispositivos.
- Não armazene credenciais, tokens, endereços, imagens nem inventários reais no repositório público.
- Não monte Google Drive nem ligue segredos ao ambiente de demonstração.
- Para câmaras próprias, valide firmware e configurações na interface e documentação do fabricante; confirme o acesso remoto e UPnP, utilize palavras-passe únicas, segmentação de rede e atualizações quando disponíveis.
- Qualquer futura dependência externa exige revisão do código, origem e versão fixa, hashes verificados e testes isolados antes de inclusão. Um hash não prova que o software seja seguro.
- O notebook deve permanecer sem resultados salvos e sem comandos de instalação/execução externos.
- Caso encontre dados sensíveis no histórico, não os publique numa issue. Revogue segredos expostos e trate da remoção do histórico separadamente.
- Não há certificação de segurança nem auditoria dinâmica dos dispositivos.
