# Aide à la rédaction

Le texte s'écrit en Markdown. Une balise HTML s'affiche telle quelle : elle n'agit pas.

## Paragraphes et mise en forme

Un retour à la ligne seul ne compte pas ; une ligne vide sépare deux paragraphes.

| On écrit | On obtient |
| --- | --- |
| `**gras**` | **gras** |
| `*italique*` | *italique* |
| `~~barré~~` | ~~barré~~ |
| `` `code` `` | `code` |
| `[texte](https://example.org)` | [texte](https://example.org) |

Une page de ce site se cite depuis la racine : `[texte](/dossier/page/)`.

<!-- if: headings -->
En début de ligne, `## Titre` fait un titre, et `### Titre` un titre plus petit.

<!-- end -->
En début de ligne, `> texte` fait une citation, et `---` seul sur sa ligne un trait.

## Listes

Une ligne vide avant la liste, puis un élément par ligne. Deux espaces de plus devant
le tiret font un sous-élément ; trois, sous un élément numéroté.

```text
- premier élément
- deuxième élément
  - un sous-élément

1. première question
2. deuxième question
```

## Mots en couleur, en petit, surlignés

Les mots entre crochets, puis un ou plusieurs noms entre accolades, chacun après un point.

| On écrit | On obtient |
| --- | --- |
| `[faux]{.rouge}` | [faux]{.rouge} |
| `[juste]{.vert}` | [juste]{.vert} |
| `[à voir]{.bleu}` | [à voir]{.bleu} |
| `[note]{.petit .gris}` | [note]{.petit .gris} |
| `[titre]{.grand}` | [titre]{.grand} |
| `[important]{.souligne}` | [important]{.souligne} |
| `[à retenir]{.surligne}` | [à retenir]{.surligne} |

Une autre couleur : `[mot]{color="#c62828"}`.

## Blocs

Une ligne `:::` suivie d'un nom, le texte, puis une ligne `:::` seule. Plusieurs noms
se mettent entre accolades.

```text
::: {.centre .cadre}
Le résultat à retenir.
:::
```

::: {.centre .cadre}
Le résultat à retenir.
:::

- `gauche`, `centre`, `droite`, `justifie` : l'alignement ; `centre` centre aussi un tableau ;
- `cadre` : un cadre autour du bloc ;
- `colonnes` : le texte sur deux colonnes ;
- `nouvellepage` : une nouvelle page à l'impression ;
- `gris`, `rouge`, `vert`, `bleu`, `petit`, `grand`, `souligne`, `surligne` : comme pour
  des mots.

Un bloc peut en contenir un autre : celui du dehors prend un deux-points de plus,
`::::`, à l'ouverture et à la fermeture.

## Encadrés

::: info
`::: info` : une précision.
:::

::: astuce
`::: astuce` : un conseil.
:::

::: attention
`::: attention` : un piège.
:::

::: danger
`::: danger` : un risque.
:::

## Tableaux

Une ligne d'en-tête, une ligne de tirets, puis une ligne par rangée. `:---:` centre une
colonne, `---:` l'aligne à droite.

```text
| Grandeur | Valeur |
| --- | ---: |
| Masse | 12 |
| Durée | 3,5 |
```

| Grandeur | Valeur |
| --- | ---: |
| Masse | 12 |
| Durée | 3,5 |

Entre `::: memelargeur` et `:::`, tous les tableaux prennent la même largeur, et leurs
colonnes courtes restent étroites.

<!-- if: math -->
## Formules

Les formules s'écrivent en LaTeX : `$x^2$` dans une phrase, `$$…$$` pour une formule
centrée, `$$…$$ (1)` pour la numéroter.

```text
L'énergie $E$ vérifie

$$E = \frac{1}{2} m v^2$$ (1)
```

L'énergie $E$ vérifie

$$E = \frac{1}{2} m v^2$$ (1)

| On écrit | On obtient |
| --- | --- |
| `$\frac{a}{b}$` | $\frac{a}{b}$ |
| `$\sqrt{2}$` | $\sqrt{2}$ |
| `$v_0$` | $v_0$ |
| `$e^{-t/\tau}$` | $e^{-t/\tau}$ |
| `$\vec{E}$` | $\vec{E}$ |

Un dollar qui n'ouvre pas une formule s'écrit `\$`.

<!-- end -->
<!-- if: images -->
## Images

`![légende](nom.png)`, où `nom.png` est le nom d'une image jointe au texte. Une image
d'un autre site ne s'affiche pas. Après un `#`, sa largeur et sa place :

```text
![Le montage](montage.png#50,centre)
```

- `25`, `50`, `75` : une part de la largeur ; `pleine` : toute la largeur ;
- `centre` ; `gauche` ou `droite`, et le texte passe à côté.

Un titre entre guillemets s'affiche sous l'image :
`![Le montage](montage.png#50,centre "Figure 1 : le montage")`.

<!-- end -->
<!-- if: pj -->
## Fichiers à télécharger

`[[pj:nom.zip]]` donne un lien vers le fichier joint `nom.zip` ;
`[[pj:nom.zip|le programme]]` choisit les mots du lien. Dans un tableau, le trait
s'écrit `\|`.

<!-- end -->
<!-- if: pdf -->
## PDF dans la page

Seul dans son paragraphe, `[[pdf:nom.pdf]]` montre le document ;
`[[pdf:nom.pdf#page=3|Le cours]]` l'ouvre à la page 3, sous un titre. Dans une phrase,
c'est un lien.

<!-- end -->
<!-- if: videos -->
## Vidéos

Seul dans son paragraphe, `[[video:adresse|légende]]` montre une vidéo de YouTube ou de
Vimeo, dont `adresse` est celle de sa page. Elle ne se charge qu'au clic. Après l'adresse,
`#t=1m30` la fait partir de là. Dans une phrase, c'est un lien.

```text
[[video:https://www.youtube.com/watch?v=abcdefghijk#t=1m30|La démonstration]]
```

<!-- end -->
<!-- if: notes -->
## Notes de bas de page

`[^1]` dans la phrase appelle une note, et une ligne `[^1]:` la donne, n'importe où dans
le texte.

```text
La Terre est à 150 millions de kilomètres du Soleil[^1].

[^1]: En moyenne, car son orbite n'est pas un cercle.
```

Les notes s'affichent à la fin, numérotées dans l'ordre des appels. À la place de `1`, un
nom sans espace convient aussi : `[^orbite]`.

<!-- end -->
<!-- if: code -->
## Code en couleur

Trois accents graves et la langue, le code, puis trois accents graves.

````text
```python
print("bonjour")
```
````

```python
print("bonjour")
```

<!-- end -->
