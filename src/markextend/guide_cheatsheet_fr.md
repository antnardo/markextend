- <!-- if: headings -->`## Titre`, <!-- end -->`**gras**`, `*italique*`, `~~barré~~`, `` `code` ``, `> citation`, listes `- ` et `1. `, tableaux `| a | b |`<!-- if: code -->, code en couleur ```` ```python ````<!-- end -->
- **Liens** : `[texte](https://…)`, `[texte](/page/)`<!-- if: pj --> ; fichier : `[[pj:nom.zip|texte]]`<!-- end --><!-- if: pdf --> ; PDF dans la page : `[[pdf:nom.pdf#page=3|Titre]]`<!-- end -->
<!-- if: images -->
- **Images** : `![texte](nom.png)` ; réglages après `#` : `![texte](nom.png#50,centre)` (25, 50, 75, pleine ; centre, gauche, droite) ; légende : `![texte](nom.png "Légende")`
<!-- end -->
<!-- if: math -->
- **Formules** : `$x^2$`, centrée `$$…$$`, numérotée `$$…$$ (1)`
<!-- end -->
<!-- if: videos -->
- **Vidéos** (YouTube, Vimeo) : `[[video:adresse#t=1m30|légende]]`
<!-- end -->
<!-- if: notes -->
- **Notes** : `un fait[^1]`, puis à part `[^1]: La note.`
<!-- end -->
- **Mots** : `[texte]{.rouge}`, `[texte]{.petit .gris}` (gris, rouge, vert, bleu, petit, grand, souligne, surligne)
- **Blocs**, fermés par `:::` : `::: centre` (gauche, droite, justifie), `::: {.petit .gris}`, `::: cadre`, `::: info`, `::: astuce`, `::: attention`, `::: danger`, `::: colonnes`, `::: memelargeur` (tableaux), `::: nouvellepage` (à l'impression)
