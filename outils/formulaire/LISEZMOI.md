# Formulaire de contribution sans compte GitHub

Le visiteur remplit le formulaire de `docs/contribuer.html`, sans compte. Un petit relais (Cloudflare Workers, gratuit) vérifie qu'il ne s'agit pas d'un robot, puis crée une issue publique sur le dépôt, étiquetée `via-formulaire`. Une photo jointe est déposée sur la branche `contributions`, jamais sur `main`, avec son lien dans l'issue.

Aucune donnée personnelle n'est demandée : pas d'adresse électronique, et le crédit (nom ou pseudonyme) est facultatif et public.

## Mise en place (une fois, par le porteur du projet)

1. **Clé GitHub.** github.com > Settings > Developer settings > Fine-grained tokens > Generate. Dépôt : seulement `inventaire-patrimoine-tunisien`. Droits : *Issues* en lecture et écriture, *Contents* en lecture et écriture (pour les photos). Durée : un an.
2. **Étiquettes** (déjà créées) : `via-formulaire`, `renseignement`, `photo`, `page`, `traduction` (à créer si absente).
   **Protéger `main`** : Settings > Rules > New branch ruleset, cible `main`, cocher « Restrict updates » (sans contournement pour la clé du formulaire). Une clé qui fuiterait ne pourrait alors écrire que sur la branche `contributions`.
3. **Cloudflare.** Créer un compte gratuit sur cloudflare.com.
   - Turnstile > Add site : domaine `benjello.github.io`, mode « Managed ». Noter la clé de site (publique) et la clé secrète.
   - Workers > Create > « Hello World », puis remplacer le code par `worker.js`, et Deploy.
   - Dans le Worker, Settings > Variables : `REPO` = `benjello/inventaire-patrimoine-tunisien`, `ORIGINE` = `https://benjello.github.io` ; secrets (chiffrés) : `GITHUB_TOKEN`, `TURNSTILE_SECRET`.
4. **Site.** Dans `docs/config.js`, renseigner `relais` (adresse du Worker, du type `https://xxx.workers.dev`) et `turnstile` (clé de site publique). Le formulaire s'active tout seul.

Aucune clé secrète ne va dans le dépôt : elles restent dans Cloudflare.

## Contrôle

- Les issues `via-formulaire` sont à vérifier comme les autres : rien n'entre dans les fiches sans source.
- Si une photo est retenue, la déposer sur Wikimedia Commons ou la copier dans le dépôt avec sa licence, puis supprimer la branche `contributions` de temps en temps.
