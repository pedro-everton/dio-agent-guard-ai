# Fundamentos de Segurança (AppSec)

Este arquivo reúne conceitos básicos de segurança de aplicações para apoiar explicações e análises de vulnerabilidades com estudantes da DIO.

## Conceitos essenciais

- **Separação entre dados e código:** a causa raiz de falhas de injeção é misturar entrada do usuário diretamente na sintaxe de um comando (SQL, shell, HTML).
- **Validação e sanitização:** nunca confiar em dados vindos do usuário; validar formato, tipo e tamanho antes de processar.
- **Autenticação e senhas:** senhas nunca devem ser armazenadas em texto puro. O padrão seguro é usar algoritmos de hash lentos e resistentes (como `scrypt`, `bcrypt` ou `Argon2`) com `salt` único por usuário.
- **Princípio do menor privilégio:** usuários, processos e conexões de banco devem ter apenas as permissões estritamente necessárias para funcionar.

## Principais vulnerabilidades para iniciantes

1. **SQL Injection (SQLi):** ocorre quando entradas do usuário são concatenadas em consultas SQL, permitindo alterar a lógica da query.
   - *Defesa:* usar queries parametrizadas (*prepared statements*).
2. **Cross-Site Scripting (XSS):** ocorre quando dados não tratados são exibidos em páginas web e executados como JavaScript no navegador da vítima.
   - *Defesa:* escapar saídas HTML e usar frameworks que fazem auto-escaping.
3. **Exposição de Dados Sensíveis:** vazamento de senhas, tokens, chaves de API ou dados pessoais por falta de criptografia, logs indevidos ou armazenamento em texto puro.
   - *Defesa:* hashing seguro de senhas, variáveis de ambiente para segredos e HTTPS.
4. **Quebra de Controle de Acesso:** quando um usuário consegue acessar recursos ou ações de outro usuário (ou de administrador) sem autorização.
   - *Defesa:* verificar permissões no servidor a cada requisição.

## Referências de mercado

- **OWASP Top 10:** lista padrão da indústria com os 10 riscos mais críticos em aplicações web.
- **MITRE ATT&CK:** base de conhecimento que descreve táticas e técnicas usadas por atacantes (ex.: **T1190 — Exploit Public-Facing Application**), útil para entender o impacto de uma falha.
