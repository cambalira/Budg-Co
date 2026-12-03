/**
 * Compteur anonyme d'inscriptions Budg&Co (Google Apps Script).
 * Aucune donnée personnelle n'est reçue : chaque appel ajoute simplement +1 pour la date du jour.
 * À coller dans la feuille « Budg&Co : compteur d'inscriptions » : Extensions > Apps Script.
 */
const FEUILLE = 'Feuille 1';
const FUSEAU = 'Europe/Paris';

function doPost() { return compter_(); }
function doGet() { return compter_(); }   // permet de tester en ouvrant l'adresse dans le navigateur

function compter_() {
  const verrou = LockService.getScriptLock();
  verrou.waitLock(10000);
  try {
    const feuille = SpreadsheetApp.getActive().getSheetByName(FEUILLE);
    const aujourdhui = Utilities.formatDate(new Date(), FUSEAU, 'yyyy-MM-dd');
    const derniere = feuille.getLastRow();
    let ligne = 0;
    if (derniere >= 2) {
      const dates = feuille.getRange(2, 1, derniere - 1, 1).getValues();
      for (let i = dates.length - 1; i >= 0; i--) {
        const d = dates[i][0];
        const texte = d instanceof Date ? Utilities.formatDate(d, FUSEAU, 'yyyy-MM-dd') : String(d);
        if (texte === aujourdhui) { ligne = i + 2; break; }
      }
    }
    if (ligne) {
      const cellule = feuille.getRange(ligne, 2);
      cellule.setValue((Number(cellule.getValue()) || 0) + 1);
    } else {
      feuille.appendRow([aujourdhui, 1]);
    }
  } finally {
    verrou.releaseLock();
  }
  return ContentService.createTextOutput('ok');
}
