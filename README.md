# Rômulo Sacramento

Analista de Sistemas em Niterói, RJ · Suporte N1/N2 e sustentação de ERP

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/light.svg">
  <img src="./assets/light.svg" alt="Rômulo Sacramento, analista de sistemas. Ficha de suporte ERP e arte em caracteres do avatar público.">
</picture>

Trabalho com suporte N1/N2 em concessionárias. Quando uma nota é rejeitada no Linx Apollo ou no NBS, confiro a mensagem e os dados da operação antes de mexer no cadastro. Registro no GLPI o que já testei, encaminho as evidências quando preciso do fornecedor e confirmo a correção com quem abriu o chamado. Na mesma rotina, também dou suporte ao Syonet e ao Tributei.

Antes de trabalhar com ERP, instalava e prestava suporte a portaria remota e controle de acesso. Aprendi ali a separar falha de comunicação, problema de cabeamento e configuração do equipamento. Hoje uso essa experiência para estudar sustentação de serviços e redes.

## Por onde começar

- **[Sistema SAVE](https://github.com/RomuloGS-47/project-pdv)** · Demonstração de caixa para lanchonete. Abra o README e registre uma venda de teste para ver como o carrinho, a baixa no estoque e o relatório se relacionam. O projeto usa JavaScript, com uma integração opcional ao Firebase.
- **[Instituto Sacramento](https://github.com/RomuloGS-47/Projeto-Instituto-Sacramento)** · Planejamento de um site institucional. Por enquanto o repositório documenta a primeira entrega e como ela será validada.
- **[Introduction to GitHub](https://github.com/RomuloGS-47/skills-introduction-to-github)** · Meu repositório de estudo do GitHub Skills, de branch até merge.
- **[RomuloGS-47](https://github.com/RomuloGS-47/RomuloGS-47)** · Este perfil. Os banners claro e escuro e o arcade ficam em [`assets/`](./assets).

## Do meu laboratório de infraestrutura

Montei um cenário em que a VPN conectava, mas o ERP não abria pelo nome. Como a porta 443 respondia pelo IP e o DNS devolvia `NXDOMAIN`, revisei a resolução de nomes antes de mexer no túnel. Corrigi o registro no ambiente de teste e voltei pelo mesmo caminho do usuário: o ERP abriu pelo endereço interno.

Nesse laboratório uso Linux, Docker Compose, Nginx e PostgreSQL. No Prometheus e no Grafana, acompanho a disponibilidade dos serviços e as conexões do banco. Em outros projetos pessoais, já usei TypeScript, Node.js e Next.js; para tarefas pontuais, uso Python e PowerShell.

## Atividade no GitHub

[![Calendário público das contribuições, com labirinto animado e cartões de atividade e tecnologias](assets/arcade-contribuicoes.svg)](https://raw.githubusercontent.com/RomuloGS-47/RomuloGS-47/main/assets/arcade-contribuicoes.svg)

**EN:** I work in ERP application support and use my home lab to practice network troubleshooting and infrastructure monitoring.
