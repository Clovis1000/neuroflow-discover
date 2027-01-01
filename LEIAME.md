# NeuroFlow Discover
## Arquitetura
Conteúdo JSON no GitHub → `build.py` → `dist/` → Cloudflare Pages. Painel Decap em `/admin/`; login GitHub por Pages Functions.
Local: `pip install -r requirements.txt && python build.py && python test.py && python -m http.server -d dist`
## 1. GitHub
Crie o repositório `neuroflow-discover` e envie o conteúdo desta pasta para a branch `main` (inclusive `.github`).
## 2. Cloudflare Pages
Conecte o repositório. Build: `python build.py`. Saída: `dist`. Variáveis: `SITE_URL` (endereço final, sem barra), `GITHUB_REPO` (usuario/repositorio).
## 3. Login do painel
GitHub > Settings > Developer settings > OAuth Apps. Callback: `SITE_URL/api/callback`. No Cloudflare, cadastre `GITHUB_CLIENT_ID` e, como segredo, `GITHUB_CLIENT_SECRET` (`PRIVATE_REPO=true` se o repositório for privado). Publique de novo.
## 4. Agendamento
Crie um Deploy Hook no Pages e salve a URL no GitHub como segredo `CF_DEPLOY_HOOK`. Execução horária, sujeita a atrasos.
## 5. Subdomínio
Somente com o domínio confirmado: Pages > Custom domains > `insights.neuroflow.com.br`; no DNS, CNAME `insights` para o endereço `*.pages.dev` do projeto. Depois atualize `SITE_URL` e o callback.
## Administração
Acesse `/admin/`. Rascunho ligado = fora do ar (desligue para publicar; religue para despublicar). Data futura = agendado. "Manchete" e "Destaque" controlam a capa. Imagens: 1200x675 ou maior, preferência WebP, com texto alternativo. Só colaboradores do repositório conseguem salvar.
## Limites
Planos gratuitos do GitHub e do Cloudflare têm cotas (builds e Functions); confira as atuais. O painel depende do jsDelivr. Rascunhos ficam visíveis em repositório público.
## Pendências
- Logotipo em arquivo oficial (o atual reproduz a tela da plataforma com texto e emoji).
- E-mail de contato (painel > Configuração).
- Confirmar domínio, razão social e o estágio de cada módulo do NeuroFlow.
- Revisar os cinco artigos e conferir cada link de fonte; são versões curtas.
- Imagens são ilustrações abstratas geradas por código.
- Política de privacidade e página de expediente.
- Google Discover e indexação não são garantidos.
