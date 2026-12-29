# Certificado TLS vencendo

> Runbook fictício, criado para estudo.

## Sintomas

- O monitoramento avisa que o certificado de `loja.example.com` vence em menos de 30 dias.
- Se já venceu, o navegador mostra "Sua conexão não é particular".
- Integrações falham com o erro `certificate has expired`.

## Diagnóstico

1. Veja as datas de validade do certificado em uso:
   `openssl s_client -connect loja.example.com:443 -servername loja.example.com </dev/null | openssl x509 -noout -dates`
2. Confira o campo `notAfter`, que é a data de vencimento.
3. No servidor, liste os certificados gerenciados pelo Certbot:
   `sudo certbot certificates`
4. Simule a renovação, sem alterar o certificado atual:
   `sudo certbot renew --dry-run`

## Solução

1. Se a simulação falhou, corrija a causa indicada no erro. As mais comuns são DNS apontando para outro servidor e porta 80 bloqueada.
2. Renove o certificado:
   `sudo certbot renew`
3. Valide a configuração do Nginx e recarregue-o para usar o novo certificado:
   `sudo nginx -t && sudo systemctl reload nginx`
4. Repita o primeiro passo do diagnóstico e confirme que a data `notAfter` mudou.

Para evitar que se repita, confirme que a renovação automática está ativa:
`systemctl list-timers | grep certbot`
