# Desenho multi-tenant

Cada cliente é um tenant isolado: inventário, incidentes e evidências levam o
identificador do tenant em toda leitura e escrita, e o pacote exportável sai
só com os dados daquele tenant. A vitrine pública roda local, sem conta e sem
dado real; a operação SaaS entra atrás de autenticação e trilha de auditoria.
