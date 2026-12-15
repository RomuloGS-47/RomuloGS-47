![Rômulo Sacramento — Analista de Sistemas, sustentação de aplicações, ERP e monitoramento](assets/perfil.svg)

<p align="center"><a href="#projeto-público">Projeto público</a> · <a href="#caso-de-laboratório">Caso de laboratório</a> · <a href="#english-summary">English summary</a></p>

Sou formado em Análise e Desenvolvimento de Sistemas e trabalho com suporte N1/N2 em concessionárias. Atendo chamados de acesso, faturamento e integração no **Linx Apollo/Bravos**, **NBS** e **CRM Syonet**. Meu ponto de partida é entender o que parou e quem foi afetado. Registro no GLPI o que já testei e valido a correção com o usuário.

## Projeto público

### [Sistema SAVE · PDV de demonstração](https://github.com/RomuloGS-47/project-pdv)

Protótipo de ponto de venda em JavaScript e Firebase. Dá para testar o carrinho e conferir se o sistema bloqueia uma quantidade maior que o estoque. A demonstração usa dados fictícios e não grava vendas.

**[Como rodar e testar](https://github.com/RomuloGS-47/project-pdv#abra-a-demonstra%C3%A7%C3%A3o)**

## Caso de laboratório

### A VPN conectava, mas o ERP não abria

O servidor respondia pela porta **TCP 443** quando acessado pelo IP, mas a consulta pelo nome retornava **NXDOMAIN**. Isso separou o problema de resolução de nomes de uma falha no túnel. Depois de ajustar o registro DNS no ambiente simulado, validei o acesso pelo endereço interno do ERP.

**No laboratório:** Linux, Docker Compose, Nginx e PostgreSQL, com Prometheus e Grafana para observar disponibilidade e métricas. Ambiente de estudo com dados fictícios, separado do meu trabalho.

## Como documento um projeto

Deixo três coisas fáceis de encontrar: **como rodar, o que mudou e como verificar se funcionou**.

## English summary

I work in **ERP application support**, handling access, invoicing and integration issues. In my personal lab, I practice infrastructure monitoring and document incidents from the first alert to recovery. The public point-of-sale demo above runs with sample data.
