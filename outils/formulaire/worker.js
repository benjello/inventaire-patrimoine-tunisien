// Relais du formulaire « Contribuer » : reçoit un envoi sans compte et crée une issue GitHub.
// Déploiement : Cloudflare Workers (voir LISEZMOI.md). Secrets attendus :
//   GITHUB_TOKEN      clé GitHub à grain fin, limitée au dépôt, droits Issues (écriture) et Contents (écriture, pour les photos)
//   TURNSTILE_SECRET  clé secrète Cloudflare Turnstile (anti-robot)
// Variables : REPO (ex. "benjello/inventaire-patrimoine-tunisien"), ORIGINE (ex. "https://benjello.github.io")
const BRANCHE = "contributions";
const TYPES_IMG = { "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp" };
const MAX_PHOTO = 6 * 1024 * 1024;

export default {
  async fetch(req, env) {
    const cors = { "Access-Control-Allow-Origin": env.ORIGINE, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type" };
    if (req.method === "OPTIONS") return new Response(null, { headers: cors });
    const rep = (code, obj) => new Response(JSON.stringify(obj), { status: code, headers: { ...cors, "Content-Type": "application/json" } });
    if (req.method !== "POST") return rep(405, { erreur: "méthode" });
    if (req.headers.get("Origin") !== env.ORIGINE) return rep(403, { erreur: "origine" });

    let f;
    try { f = await req.formData(); } catch { return rep(400, { erreur: "formulaire illisible" }); }
    if (f.get("site_web")) return rep(200, { ok: true }); // pot de miel : les robots remplissent ce champ caché

    // Vérification anti-robot
    const v = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
      method: "POST", body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: f.get("cf-turnstile-response") || "", remoteip: req.headers.get("CF-Connecting-IP") || "" }) });
    if (!(await v.json()).success) return rep(403, { erreur: "vérification anti-robot échouée" });

    const txt = (k, max = 4000) => String(f.get(k) || "").trim().slice(0, max)
      .replace(/@/g, "@​")            // pas de mention GitHub involontaire
      .replace(/<!--|-->/g, "");
    const type = ["renseignement", "photo", "page", "traduction"].includes(f.get("type")) ? f.get("type") : "renseignement";
    const fiche = /^TN-\d{4}$/.test(f.get("fiche") || "") ? f.get("fiche") : "";
    const message = txt("message"), source = txt("source", 1000), credit = txt("credit", 120), licence = txt("licence", 60);
    const terme = txt("terme", 300), langue = ["arabe", "anglais"].includes(f.get("langue")) ? f.get("langue") : "arabe";
    if (type === "traduction" ? !message || !terme : message.length < 10) return rep(400, { erreur: type === "traduction" ? "terme ou traduction manquant" : "message trop court" });
    if (type === "photo" && !source && !(f.get("photo") instanceof File)) return rep(400, { erreur: "photo ou lien manquant" });

    const gh = (chemin, opts = {}) => fetch(`https://api.github.com/repos/${env.REPO}${chemin}`, {
      ...opts, headers: { Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github+json", "User-Agent": "formulaire-inventaire", ...(opts.headers || {}) } });

    // Photo éventuelle : déposée sur la branche « contributions », jamais sur main
    let lienPhoto = "";
    const photo = f.get("photo");
    if (photo instanceof File && photo.size) {
      const ext = TYPES_IMG[photo.type];
      if (!ext || photo.size > MAX_PHOTO) return rep(400, { erreur: "photo : JPEG, PNG ou WebP, 6 Mo au plus" });
      let b = await gh(`/git/ref/heads/${BRANCHE}`);
      if (b.status === 404) {
        const main = await (await gh("/git/ref/heads/main")).json();
        await gh("/git/refs", { method: "POST", body: JSON.stringify({ ref: `refs/heads/${BRANCHE}`, sha: main.object.sha }) });
      }
      const buf = new Uint8Array(await photo.arrayBuffer());
      // Vérifie la signature du fichier, sans se fier au type annoncé par le navigateur
      const h = [...buf.subarray(0, 12)], txt4 = i => String.fromCharCode(...h.slice(i, i + 4));
      const vrai = ext === "jpg" ? h[0] === 0xFF && h[1] === 0xD8 && h[2] === 0xFF
        : ext === "png" ? h[0] === 0x89 && txt4(1).startsWith("PNG")
        : txt4(0) === "RIFF" && txt4(8) === "WEBP";
      if (!vrai) return rep(400, { erreur: "le fichier n'est pas une image valide" });
      let bin = ""; for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode(...buf.subarray(i, i + 0x8000));
      const nom = `contributions/${new Date().toISOString().slice(0, 10)}-${fiche || "sans-fiche"}-${crypto.randomUUID().slice(0, 8)}.${ext}`;
      const put = await gh(`/contents/${nom}`, { method: "PUT", body: JSON.stringify({ message: `Photo proposée ${fiche}`.trim(), content: btoa(bin), branch: BRANCHE }) });
      if (!put.ok) return rep(502, { erreur: "dépôt de la photo impossible" });
      lienPhoto = `https://github.com/${env.REPO}/blob/${BRANCHE}/${nom}`;
    }

    const titre = type === "traduction"
      ? `[Traduction ${langue}] ${terme.slice(0, 80)} (formulaire)`
      : `[${fiche || "nouveau"}] ${({ renseignement: "Renseignement", photo: "Photo proposée", page: "Page à lire" })[type]} (formulaire)`;
    const corps = [
      "_Envoyé sans compte GitHub depuis le formulaire du site. À vérifier avant toute intégration._", "",
      type === "traduction" ? null : fiche ? `**Fiche :** ${fiche}` : "**Fiche :** nouvel objet ou non précisée",
      `**Type :** ${type}`,
      type === "traduction" ? `**Terme :** ${terme}\n**Langue :** ${langue}` : null,
      "", type === "traduction" ? "**Traduction proposée**" : "**Message**", "", message, "",
      `**Source :** ${source || "non indiquée"}`,
      lienPhoto ? `**Photo :** ${lienPhoto}` : null,
      licence ? `**Licence déclarée :** ${licence}` : null,
      credit ? `**Crédit demandé :** ${credit}` : null,
    ].filter(l => l !== null).join("\n");
    const iss = await gh("/issues", { method: "POST", body: JSON.stringify({ title: titre, body: corps, labels: ["via-formulaire", type] }) });
    if (!iss.ok) return rep(502, { erreur: "création de l'issue impossible" });
    const j = await iss.json();
    return rep(200, { ok: true, url: j.html_url, numero: j.number });
  },
};
