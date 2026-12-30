- **Paragraphes** : une ligne vide les sépare ; un retour à la ligne seul ne compte pas.
- **Mise en forme** : `**gras**`, `*italique*`, `~~barré~~`, `` `code` `` ; en début de ligne, `> texte` pour une citation.
<!-- if: headings -->
- **Titres** : `## Titre`, puis `### Titre` pour un titre plus petit.
<!-- end -->
- **Liens** : `[texte](https://example.org)` ; une page de ce site, depuis la racine : `[texte](/dossier/page/)`.
- **Listes** : une ligne vide avant, puis un élément par ligne ; numérotée, avec `1.`, `2.`…
  ```text
  - premier élément
  - deuxième élément
    - un sous-élément
  ```
- **Tableaux** : une ligne d'en-tête, une ligne de tirets (`:---:` centre la colonne), puis une ligne par rangée.
  ```text
  | Grandeur | Valeur |
  | --- | :---: |
  | Masse | 12 |
  ```
- **Quelques mots** : `[ces mots]{.rouge}`, ou plusieurs noms, `[ces mots]{.petit .gris}`. Les noms : `gris`, `rouge`, `vert`, `bleu`, `petit`, `grand`, `souligne`, `surligne`.
- **Un passage entier** : `::: centre` sur une ligne, le texte, puis `:::` seul sur une ligne. En plus des noms ci-dessus : `gauche`, `centre` (un tableau aussi), `droite`, `justifie`, `cadre`, `colonnes`, `nouvellepage` (à l'impression), `memelargeur` (pour des tableaux).
  ```text
  ::: {.centre .cadre}
  Le résultat à retenir.
  :::
  ```
- **Encadrés** : de même, avec `::: info`, `::: astuce`, `::: attention` ou `::: danger`.
<!-- if: math -->
- **Formules**, en LaTeX : `$x^2$` dans une phrase, `$$…$$` pour une formule centrée, `$$…$$ (1)` pour la numéroter. Par exemple `$\frac{a}{b}$`, `$\sqrt{2}$`, `$v_0$`, `$e^{-t/\tau}$`, `$\vec{E}$`.
<!-- end -->
<!-- if: images -->
- **Images** jointes au texte : `![légende](nom.png)`, ou `![légende](nom.png#50,centre)` avec une largeur (`25`, `50`, `75`, `pleine`) et une place (`centre`, `gauche`, `droite`). Un titre sous l'image : `![légende](nom.png "Figure 1")`.
<!-- end -->
<!-- if: pj -->
- **Fichiers** à télécharger : `[[pj:nom.zip]]`, ou `[[pj:nom.zip|texte du lien]]`.
<!-- end -->
<!-- if: pdf -->
- **PDF** montré dans la page : `[[pdf:nom.pdf]]`, seul dans son paragraphe ; à la page 3 et sous un titre : `[[pdf:nom.pdf#page=3|Titre]]`.
<!-- end -->
<!-- if: videos -->
- **Vidéos** de YouTube ou de Vimeo : `[[video:adresse|légende]]`, seul dans son paragraphe ; `#t=1m30` après l'adresse la fait partir de là.
<!-- end -->
<!-- if: notes -->
- **Notes de bas de page** : `[^1]` dans la phrase, puis `[^1]: La note.` sur une ligne à part.
<!-- end -->
<!-- if: code -->
- **Code en couleur** : ```` ```python ```` sur une ligne, le code, puis ```` ``` ```` seul sur une ligne.
<!-- end -->
- **HTML** : une balise s'affiche telle quelle, elle n'agit pas.
