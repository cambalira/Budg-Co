// Exemple (non testé) : envoi de l'e-mail de bienvenue avec Cloudflare Workers et le service Resend.
// Variables à définir : RESEND_API_KEY (secret), FROM (ex. "Budg&Co <bonjour@votre-domaine.fr>"), CONFIRM_BASE (ex. https://votre-site.fr/confirmer)
// Avant la production : créer un vrai compte utilisateur (mot de passe côté serveur), signer le lien de confirmation, limiter les envois.
import TEMPLATE from '../email/bienvenue.html';
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export default {
  async fetch(req, env) {
    if (req.method !== 'POST') return new Response('Méthode non autorisée', { status: 405 });
    const { email, prenom, newsletter } = await req.json().catch(() => ({}));
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email || '')) return new Response('Adresse invalide', { status: 400 });
    const token = crypto.randomUUID();                       // à enregistrer côté serveur pour valider le lien
    const news = newsletter ? "Vous recevrez les nouveautés et offres spéciales de Budg&amp;Co. Si vous ne souhaitez plus recevoir ces messages, vous pouvez à tout moment vous désinscrire en vous rendant sur la page « Réglages » de votre profil Budg&amp;Co." : '';
    const html = TEMPLATE.replaceAll('{{prenom}}', esc(prenom || '')).replaceAll('{{email}}', esc(email))
      .replaceAll('{{lien_confirmation}}', `${env.CONFIRM_BASE}?t=${token}`).replace('{{bloc_newsletter}}', news);
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST', headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
      body: JSON.stringify({ from: env.FROM, to: [email], subject: 'Bienvenue sur Budg&Co', html })
    });
    return new Response(r.ok ? 'ok' : 'Échec de l\'envoi', { status: r.ok ? 200 : 502 });
  }
};
