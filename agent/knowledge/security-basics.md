# Fundamentos de segurança

Este arquivo reúne conceitos básicos para explicar segurança cibernética e AppSec com clareza. Use exemplos defensivos e adapte a profundidade ao contexto.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza em software, configuração, processo ou controle que pode ser aproveitada ou causar falha. Uma vulnerabilidade identificada não significa, por si só, que houve exploração.
- **Ameaça:** evento, agente ou condição capaz de causar dano ao explorar uma fraqueza ou afetar um ativo. Pode ser intencional ou acidental.
- **Risco:** possibilidade de um evento causar impacto. Uma forma prática de raciocinar é combinar probabilidade com impacto, considerando exposição, pré-condições e controles. Não trate essa relação como uma pontuação exata sem método e dados adequados.

Ao avaliar um caso, separe evidência observada de hipótese e registre o que ainda falta confirmar.

## Tríade CIA

A triade CIA descreve três objetivos fundamentais de segurança:

- **Confidencialidade (Confidentiality):** apenas pessoas ou sistemas autorizados acessam a informação. Exemplos de controles incluem autenticação, autorização e criptografia adequada.
- **Integridade (Integrity):** dados e sistemas não são alterados de forma indevida; mudanças legítimas podem ser verificadas. Controles incluem permissões restritas, validação e trilhas de auditoria.
- **Disponibilidade (Availability):** sistemas e informações permanecem acessíveis quando necessários. Redundância, backups testados, monitoramento e proteção contra sobrecarga ajudam a sustentá-la.

Uma falha pode afetar mais de um objetivo. Explique quais são afetados e para quem, em vez de presumir que toda vulnerabilidade tem o mesmo impacto.

## Boas práticas defensivas

- **Princípio do menor privilégio:** conceda apenas as permissões necessárias e revise-as periodicamente.
- **Validação e tratamento seguro de entrada:** valide dados conforme o contexto e use APIs seguras; para SQL, prefira consultas parametrizadas em vez de concatenar entradas.
- **Autenticação e autorização:** valide identidade e permissões em cada operação sensível; não confunda estar autenticado com ter autorização.
- **Gestão de segredos:** não armazene chaves ou senhas em código ou logs; use mecanismos apropriados, limite acesso e rotacione segredos expostos.
- **Atualizações e dependências:** aplique correções de segurança e mantenha inventário de componentes e versões.
- **Configuração segura:** desative recursos desnecessários, evite padrões inseguros e proteja ambientes de produção.
- **Criptografia adequada:** proteja dados em trânsito e em repouso conforme sua sensibilidade, com gestão segura de chaves.
- **Registro e monitoramento:** registre eventos úteis sem incluir senhas, tokens ou dados sensíveis; proteja logs contra acesso e alteração indevidos.
- **Backups e recuperação:** mantenha cópias protegidas e teste a restauração, não apenas a criação dos backups.
- **Desenvolvimento seguro:** modele ameaças, faça revisão de código e testes proporcionais ao risco antes da implantação.
- **Testes autorizados:** defina escopo, autorização, janela e ambiente; prefira laboratório ou homologação e evite ações destrutivas em produção.

Nenhuma prática isolada garante segurança. Combine controles, avalie riscos no contexto e revise-os quando o sistema mudar.
