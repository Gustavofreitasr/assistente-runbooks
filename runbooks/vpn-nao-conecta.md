# VPN não conecta

> Runbook fictício, criado para estudo.

## Sintomas

- O cliente de VPN fica em "Conectando..." e termina com erro de tempo esgotado.
- O cliente mostra "Falha de autenticação".
- Sites internos, como `intranet.example.com`, não abrem, mas a internet funciona.

## Diagnóstico

1. Confirme que a internet funciona sem a VPN, abrindo um site público.
2. Verifique se o nome do servidor de VPN é resolvido pelo DNS:
   `nslookup vpn.example.com`
3. No Windows (PowerShell), teste se a porta do servidor responde:
   `Test-NetConnection vpn.example.com -Port 443`
4. Veja se o problema afeta uma pessoa ou várias. Se forem várias, suspeite do servidor.
5. Leia a mensagem de erro no log do cliente de VPN.

## Solução

- **Sem internet:** resolva a conexão local antes de mexer na VPN.
- **DNS não resolve o nome:** limpe o cache com `ipconfig /flushdns` e tente de novo.
- **Porta não responde:** teste em outra rede, como a do celular. Se funcionar, a rede original está bloqueando a VPN.
- **Falha de autenticação:** confira usuário, senha expirada e o código do segundo fator (MFA).
- **Várias pessoas afetadas:** acione a equipe de redes para verificar o servidor de VPN.

Para confirmar a correção, conecte a VPN e abra `intranet.example.com`.
