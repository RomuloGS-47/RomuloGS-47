# Rômulo Sacramento

Analista de Sistemas em Niterói, RJ · Suporte N1/N2 e sustentação de ERP

[![Calendário público das contribuições, com labirinto animado e cartões de atividade e tecnologias](assets/arcade-contribuicoes.svg)](https://raw.githubusercontent.com/RomuloGS-47/RomuloGS-47/main/assets/arcade-contribuicoes.svg)

Trabalho com suporte a concessionárias. Quando uma nota rejeita no Linx Apollo ou no NBS, começo pela mensagem de erro e pelos dados da operação. Registro no GLPI o que já testei para não repetir trabalho. Se preciso acionar o fornecedor, mando as evidências e depois confirmo com o usuário se voltou a funcionar.

Antes disso, trabalhei com portaria remota, câmeras IP e controle de acesso. Foi ali que comecei a gostar da parte de redes. Hoje estudo infraestrutura e monitoramento no meu laboratório.

### Um chamado que montei no laboratório

A VPN conectava, mas o ERP não abria pelo nome. Testei a porta 443: pelo IP, respondia. O DNS devolvia `NXDOMAIN`. Corrigi o registro no ambiente de teste e refiz o acesso pelo nome. Esse cenário me ajudou a ver na prática por que uma VPN conectada não garante que o usuário consiga chegar ao sistema.

### Um projeto para testar

**[Sistema SAVE](https://github.com/RomuloGS-47/project-pdv)**: um ponto de venda simples para lanchonetes. No modo demo, dá para montar um carrinho e tentar pedir mais unidades do que o estoque permite. [O passo a passo está no README do projeto.](https://github.com/RomuloGS-47/project-pdv#abra-a-demonstra%C3%A7%C3%A3o)

**EN:** I work in ERP application support. I use my home lab to practice network troubleshooting and infrastructure monitoring.
