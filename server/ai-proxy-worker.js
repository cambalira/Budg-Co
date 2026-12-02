// Proxy minimal (Cloudflare Workers) entre l'app Budg&Co et l'API Claude.
// La clé d'API reste ici, jamais dans l'application.
// Déploiement : wrangler secret put ANTHROPIC_API_KEY ; wrangler deploy ; puis mettre l'URL dans AI_ENDPOINT (build/app.tpl.html).
// À faire avant la mise en production : limiter les appels par utilisateur (quota, authentification), restreindre ALLOWED_ORIGIN,
// ne rien journaliser du contenu des images, et mettre à jour la politique de confidentialité.
const ALLOWED_ORIGIN = '*';   // remplacez par l'origine de votre app (par exemple https://localhost pour Capacitor Android, capacitor://localhost pour iOS)
const MODEL = 'claude-sonnet-5-5';

const prompt = today => `Tu lis la photo d'un justificatif de dépense (ticket de caisse, quittance de loyer, facture, reçu). Date du jour : ${today}.
Réponds uniquement par un objet JSON, sans aucun autre texte :
{"document":"ticket|quittance|facture|autre","commercant":"nom court ou null","total":nombre,"date":"AAAA-MM-JJ ou null","categorie":"logement|courses|resto|loisirs|shopping|abos|transport","libelle":"libellé court","confiance":nombre entre 0 et 1}
Règles : total = montant total TTC payé (dernier TOTAL, pas la TVA, pas les espèces rendues ; pour une quittance, loyer + charges), avec un point décimal. Dates françaises JJ/MM/AAAA. confiance proche de 0 si la photo est illisible.`;

const cors = { 'access-control-allow-origin': ALLOWED_ORIGIN, 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'POST, OPTIONS' };

export default {
  async fetch(req, env) {
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors });
    if (req.method !== 'POST') return new Response('Méthode non autorisée', { status: 405, headers: cors });
    let body;
    try { body = await req.json(); } catch { return new Response('JSON invalide', { status: 400, headers: cors }); }
    const m = /^data:(image\/(?:jpeg|png|webp));base64,(.+)$/.exec(body.image || '');
    if (!m || m[2].length > 6_000_000) return new Response('Image invalide ou trop lourde', { status: 400, headers: cors });
    const r = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: { 'x-api-key': env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01', 'content-type': 'application/json' },
      body: JSON.stringify({ model: MODEL, max_tokens: 400, messages: [{ role: 'user', content: [
        { type: 'image', source: { type: 'base64', media_type: m[1], data: m[2] } },
        { type: 'text', text: prompt(String(body.today || '').slice(0, 10)) } ] }] })
    });
    if (!r.ok) return new Response('Erreur du service d\'IA', { status: 502, headers: cors });
    const data = await r.json();
    const text = (data.content || []).map(c => c.text || '').join('');
    const j = text.slice(text.indexOf('{'), text.lastIndexOf('}') + 1);
    return new Response(j, { headers: { ...cors, 'content-type': 'application/json' } });
  }
};
