# Aide à la rédaction

[English](WRITING_EN.md)

Cette page décrit toute la syntaxe ; un site peut n'en offrir qu'une partie. GitHub ne montre
ni les couleurs, ni les cadres, ni les blocs : le résultat y est approché, ou décrit entre
parenthèses.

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

En début de ligne, `## Titre` fait un titre, et `### Titre` un titre plus petit.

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
| `[faux]{.rouge}` | faux *(rouge)* |
| `[juste]{.vert}` | juste *(vert)* |
| `[à voir]{.bleu}` | à voir *(bleu)* |
| `[note]{.petit .gris}` | note *(petit, gris)* |
| `[titre]{.grand}` | titre *(grand)* |
| `[important]{.souligne}` | important *(souligne)* |
| `[à retenir]{.surligne}` | à retenir *(surligne)* |

Une autre couleur : `[mot]{color="#c62828"}`.

## Blocs

Une ligne `:::` suivie d'un nom, le texte, puis une ligne `:::` seule. Plusieurs noms
se mettent entre accolades.

```text
::: {.centre .cadre}
Le résultat à retenir.
:::
```

<table align="center"><tr><td>Le résultat à retenir.</td></tr></table>

- `gauche`, `centre`, `droite`, `justifie` : l'alignement ; `centre` centre aussi un tableau ;
- `cadre` : un cadre autour du bloc ;
- `colonnes` : le texte sur deux colonnes ;
- `nouvellepage` : une nouvelle page à l'impression ;
- `gris`, `rouge`, `vert`, `bleu`, `petit`, `grand`, `souligne`, `surligne` : comme pour
  des mots.

Un bloc peut en contenir un autre : celui du dehors prend un deux-points de plus,
`::::`, à l'ouverture et à la fermeture.

## Encadrés

> [!NOTE]
> `::: info` : une précision.

> [!TIP]
> `::: astuce` : un conseil.

> [!WARNING]
> `::: attention` : un piège.

> [!CAUTION]
> `::: danger` : un risque.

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

## Formules

Les formules s'écrivent en LaTeX : `$x^2$` dans une phrase, `$$…$$` pour une formule
centrée, `$$…$$ (1)` pour la numéroter.

```text
L'énergie $E$ vérifie

$$E = \frac{1}{2} m v^2$$ (1)
```

L'énergie $E$ vérifie

$$E = \frac{1}{2} m v^2 \qquad (1)$$

| On écrit | On obtient |
| --- | --- |
| `$\frac{a}{b}$` | $\frac{a}{b}$ |
| `$\sqrt{2}$` | $\sqrt{2}$ |
| `$v_0$` | $v_0$ |
| `$e^{-t/\tau}$` | $e^{-t/\tau}$ |
| `$\vec{E}$` | $\vec{E}$ |

Un dollar qui n'ouvre pas une formule s'écrit `\$`.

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

## Fichiers à télécharger

`[[pj:nom.zip]]` donne un lien vers le fichier joint `nom.zip` ;
`[[pj:nom.zip|le programme]]` choisit les mots du lien. Dans un tableau, le trait
s'écrit `\|`.

## PDF dans la page

Seul dans son paragraphe, `[[pdf:nom.pdf]]` montre le document ;
`[[pdf:nom.pdf#page=3|Le cours]]` l'ouvre à la page 3, sous un titre. Dans une phrase,
c'est un lien.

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
