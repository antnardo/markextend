# Aide à la rédaction

[English](WRITING_EN.md)

Le texte s'écrit en Markdown : quelques signes, posés autour des mots ou en début de ligne,
donnent la mise en forme. Cette page explique toute la syntaxe, avec le résultat sous
chaque exemple.

- **Un site peut n'en offrir qu'une partie** : sans images, sans formules ou sans fichiers,
  par exemple. Son aide à lui dit ce qu'il accepte.
- **Les couleurs et les polices changent d'un site à l'autre.** Les images de cette page
  montrent l'aspect par défaut.
- **Le HTML n'agit pas** : une balise comme `<b>` s'affiche telle quelle.

## Sommaire

- [L'essentiel](#lessentiel)
- [Paragraphes et retours à la ligne](#paragraphes-et-retours-à-la-ligne)
- [Gras, italique, barré](#gras-italique-barré)
- [Titres](#titres)
- [Citations et traits](#citations-et-traits)
- [Liens](#liens)
- [Listes](#listes)
- [Tableaux](#tableaux)
- [Mots en couleur, en petit, surlignés](#mots-en-couleur-en-petit-surlignés)
- [Blocs](#blocs)
- [Encadrés](#encadrés)
- [Formules](#formules)
- [Images](#images)
- [Fichiers à télécharger](#fichiers-à-télécharger)
- [PDF dans la page](#pdf-dans-la-page)
- [Vidéos](#vidéos)
- [Notes de bas de page](#notes-de-bas-de-page)
- [Code](#code)
- [Écrire un signe tel quel](#écrire-un-signe-tel-quel)
- [Un exemple complet](#un-exemple-complet)
- [Quand le résultat surprend](#quand-le-résultat-surprend)
- [Tous les noms](#tous-les-noms)

## L'essentiel

| Pour obtenir | On écrit |
| --- | --- |
| du gras, de l'italique | `**gras**`, `*italique*` |
| un titre | `## Titre` |
| un lien | `[texte](https://example.org)` |
| une liste | `- premier`, puis `- deuxième` à la ligne |
| des mots en rouge | `[ces mots]{.rouge}` |
| un passage centré | `::: centre`, le passage, puis `:::`, chacun sur sa ligne |
| une formule | `$x^2$` |
| une image | `![description](nom.png)` |
| un fichier joint | `[[pj:nom.zip\|texte du lien]]` |
| une vidéo | `[[video:adresse\|légende]]`, seul dans son paragraphe |
| une note de bas de page | `un fait[^1]`, puis `[^1]: La note.` sur une ligne à part |

## Paragraphes et retours à la ligne

Une **ligne vide** sépare deux paragraphes. Un retour à la ligne seul ne compte pas : le
texte continue sur la même ligne. Pour aller à la ligne sans changer de paragraphe, la
ligne se termine par `\`, ou par deux espaces.

```markdown
Cette phrase est écrite
sur deux lignes, mais s'affiche d'un trait.

Une ligne vide commence un paragraphe.

12 rue des Lilas\
75000 Paris
```

<img src="images/paragraphs-fr.png" alt="Trois paragraphes, le dernier sur deux lignes" width="680">

## Gras, italique, barré

```markdown
Un mot en **gras**, en *italique*, en ***gras italique***, ~~barré~~,
ou écrit comme du `code`.
```

<img src="images/emphasis-fr.png" alt="Les mots mis en forme" width="680">

Les signes touchent les mots : `** gras **`, avec des espaces à l'intérieur, reste tel quel.

## Titres

Des `#` en début de ligne, puis **une espace**, puis le titre. Plus il y a de `#`, plus le
titre est petit, jusqu'à six. Un seul `#` est d'ordinaire réservé au titre de la page :
mieux vaut commencer à deux.

```markdown
## Le montage

### Le matériel

Une masse et un ressort.
```

<img src="images/headings-fr.png" alt="Un titre, un titre plus petit et une phrase" width="680">

## Citations et traits

`>` en début de ligne fait une citation. `---`, seul entre deux lignes vides, trace un
trait.

```markdown
> Une citation peut tenir
> sur plusieurs lignes.
>
> Et compter plusieurs paragraphes.

---

La suite du texte.
```

<img src="images/quotation-fr.png" alt="Une citation de deux paragraphes, un trait et une phrase" width="680">

Sans la ligne vide au-dessus, `---` transforme la ligne qui le précède en titre.

## Liens

Les mots à cliquer entre crochets, puis l'adresse entre parenthèses, **sans espace** entre
les deux.

```markdown
Voir [le site officiel](https://example.org), [une page de ce site](/dossier/page/),
ou écrire à [l'accueil](mailto:accueil@example.org).

L'adresse seule, entre chevrons : <https://example.org>.
```

<img src="images/links-fr.png" alt="Des liens dans une phrase" width="680">

- Une page du même site se cite depuis la racine, avec un `/` au début :
  `[texte](/dossier/page/)`.
- Une adresse écrite seule, sans chevrons, n'est pas cliquable.
- Une adresse qui contient des espaces se met entre chevrons :
  `[texte](</mon dossier/page/>)`.

## Listes

Un élément par ligne, après `-` et une espace, ou `1.` et une espace. Un sous-élément se
décale sous le texte de l'élément : **deux espaces** sous un tiret, **trois** sous un
numéro.

```markdown
- premier élément
- deuxième élément
  - un sous-élément
  - un autre

1. première question
2. deuxième question
   - une précision
3. troisième question
```

<img src="images/lists-fr.png" alt="Une liste à puces et une liste numérotée, avec des sous-éléments" width="680">

La numérotation part du premier numéro écrit et avance de un en un. Une liste qui commence
à un autre numéro que 1 demande une ligne vide avant elle.

Un élément peut contenir plusieurs paragraphes, une formule ou un tableau, à condition de
les décaler de la même façon :

```markdown
4. Mesurer la masse.

   Attendre que l'affichage soit stable.

5. Noter le résultat.
```

<img src="images/long-list-fr.png" alt="Une liste qui commence à 4, dont un élément a deux paragraphes" width="680">

## Tableaux

Une ligne d'en-tête, une ligne de tirets, puis une ligne par rangée. Les barres `|`
séparent les colonnes ; elles n'ont pas besoin d'être alignées. Les deux-points de la
ligne de tirets règlent l'alignement :

| Tirets | Colonne |
| --- | --- |
| `---` | à gauche |
| `:---:` | centrée |
| `---:` | à droite |

```markdown
| Grandeur | Symbole | Valeur |
| --- | :---: | ---: |
| Masse | $m$ | 12,5 |
| Durée | $\tau$ | **3,25** |
```

<img src="images/table-fr.png" alt="Un tableau de trois colonnes, alignées à gauche, au centre et à droite" width="680">

- Une case accepte du gras, une couleur, un lien ou une formule, mais ni liste, ni retour
  à la ligne.
- Une barre dans une case s'écrit `\|`, même dans une formule ou une balise :
  `[[pj:nom.zip\|texte]]`.
- Une case en trop par rapport à l'en-tête disparaît.
- Pour centrer le tableau lui-même, on l'entoure de `::: centre` et `:::`.

### Des tableaux de même largeur

Un tableau est aussi large que son contenu. Entre `::: memelargeur` et `:::`, tous
prennent toute la largeur, et leurs colonnes courtes restent étroites.

```markdown
::: memelargeur
| Jour | Travail à faire |
| --- | --- |
| Lundi | Lire le premier chapitre |

| Jour | Travail à faire |
| --- | --- |
| Mercredi | Reprendre les exercices du premier chapitre et préparer le deuxième |
:::
```

<img src="images/samewidth-fr.png" alt="Deux tableaux de même largeur, dont la première colonne reste étroite" width="680">

## Mots en couleur, en petit, surlignés

Les mots entre crochets, puis un nom entre accolades, **précédé d'un point** et sans espace
entre `]` et `{`. Plusieurs noms se suivent, séparés par une espace.

```markdown
[gris]{.gris}, [rouge]{.rouge}, [vert]{.vert}, [bleu]{.bleu},
[petit]{.petit}, [grand]{.grand}, [souligné]{.souligne}, [surligné]{.surligne}

Plusieurs à la fois : [une remarque discrète]{.petit .gris},
[**à rendre lundi**]{.rouge .souligne}.

Une autre couleur : [violet]{color="#7b1fa2"} ou [orange]{color=orange}.
```

<img src="images/words-fr.png" alt="Des mots en couleur, petits, grands, soulignés et surlignés" width="680">

Avec `color`, la couleur est un nom anglais (`orange`, `purple`, `teal`…) ou un code à trois
ou six chiffres hexadécimaux, comme `#7b1fa2`. Le code se met entre guillemets.

## Blocs

Pour agir sur un passage entier : une ligne `:::` suivie d'un nom, le passage, puis une
ligne `:::` seule. Le passage peut contenir des paragraphes, des listes, des tableaux ou
des formules.

```markdown
::: centre
Ce paragraphe est centré.
:::

::: droite
Celui-ci est à droite.
:::

::: cadre
Et celui-ci dans un cadre.
:::
```

<img src="images/blocks-fr.png" alt="Un paragraphe centré, un à droite et un dans un cadre" width="680">

| Nom | Effet |
| --- | --- |
| `gauche`, `centre`, `droite`, `justifie` | l'alignement ; `centre` centre aussi un tableau |
| `cadre` | un cadre autour du passage |
| `colonnes` | le passage sur deux colonnes, si l'écran est assez large |
| `gris`, `rouge`, `vert`, `bleu` | la couleur |
| `petit`, `grand`, `souligne`, `surligne` | comme pour des mots |
| `memelargeur` | [des tableaux de même largeur](#des-tableaux-de-même-largeur) |
| `nouvellepage` | une nouvelle page à l'impression ; rien à l'écran |
| `info`, `astuce`, `attention`, `danger` | [un encadré](#encadrés) |

### Plusieurs noms

Ils se mettent entre accolades, chacun après un point. Une couleur libre s'y ajoute avec
`color`.

```markdown
::: {.centre .cadre .grand}
Le résultat à retenir.
:::

::: {.petit color="#7b1fa2"}
Une note en petit, en violet.
:::
```

<img src="images/block-names-fr.png" alt="Une phrase grande, centrée et encadrée, puis une note violette" width="680">

### Un bloc dans un autre

Celui du dehors prend **un deux-points de plus**, à l'ouverture et à la fermeture. Avec
trois partout, un `:::` fermerait le mauvais bloc.

```markdown
:::: cadre
Avant de commencer :

::: attention
Débrancher l'appareil.
:::

Puis ouvrir le boîtier.
::::
```

<img src="images/nested-blocks-fr.png" alt="Un encadré d'attention à l'intérieur d'un cadre" width="680">

### Deux colonnes

```markdown
::: colonnes
**Avantages**

- rapide
- peu coûteux

**Inconvénients**

- moins précis
- bruyant
:::
```

<img src="images/columns-fr.png" alt="Deux listes côte à côte" width="680">

Le texte remplit la première colonne, puis la deuxième : l'endroit de la coupure dépend de
la longueur de chaque partie.

### Une nouvelle page à l'impression

```text
::: nouvellepage
:::
```

Ce qui suit commence une page sur le papier ou dans un PDF imprimé depuis le navigateur.

## Encadrés

Quatre blocs pour attirer l'attention, du plus calme au plus grave.

```markdown
::: info
Une précision utile.
:::

::: astuce
Un conseil pour aller plus vite.
:::

::: attention
Un piège à éviter.
:::

::: danger
Un risque réel.
:::
```

<img src="images/callouts-fr.png" alt="Quatre encadrés de couleurs différentes" width="680">

L'encadré n'a pas de titre à lui : une première ligne en gras en tient lieu.

## Formules

Les formules s'écrivent en LaTeX : entre deux `$` dans une phrase, entre `$$` pour une
formule centrée sur sa ligne. Un nombre entre parenthèses après les `$$` la numérote ;
elle est alors seule entre deux lignes vides.

```markdown
L'énergie cinétique $E_c$ d'une masse $m$ vaut

$$E_c = \frac{1}{2} m v^2$$ (1)

et se conserve si aucune force ne travaille :

$$\frac{dE_c}{dt} = 0$$
```

<img src="images/formulas-fr.png" alt="Une formule numérotée et une formule centrée" width="680">

### Les écritures courantes

```markdown
| On écrit | On obtient |
| --- | --- |
| `x^2`, `x^{10}` | $x^2$, $x^{10}$ |
| `v_0`, `v_{max}` | $v_0$, $v_{max}$ |
| `\frac{a}{b}` | $\frac{a}{b}$ |
| `\sqrt{2}`, `\sqrt[3]{x}` | $\sqrt{2}$, $\sqrt[3]{x}$ |
| `\alpha, \Delta, \omega` | $\alpha, \Delta, \omega$ |
| `\vec{E}`, `\overrightarrow{AB}` | $\vec{E}$, $\overrightarrow{AB}$ |
| `\sin x`, `\ln x`, `e^{-t/\tau}` | $\sin x$, $\ln x$, $e^{-t/\tau}$ |
| `a \times b`, `a \cdot b` | $a \times b$, $a \cdot b$ |
| `\leq, \geq, \neq, \approx` | $\leq, \geq, \neq, \approx$ |
| `\int_0^1 f(x)\,dx` | $\int_0^1 f(x)\,dx$ |
| `\sum_{k=1}^{n} k` | $\sum_{k=1}^{n} k$ |
| `3{,}5\ \text{m}` | $3{,}5\ \text{m}$ |
```

<img src="images/common-formulas-fr.png" alt="Un tableau d'écritures LaTeX et de leur résultat" width="680">

Des accolades groupent ce qui va ensemble : `x^10` ne met que le 1 en exposant, `x^{10}`
tout le nombre. Les mots se mettent dans `\text{…}`.

### Sur plusieurs lignes

`\\` passe à la ligne, et `&` marque l'endroit où les lignes s'alignent.

```markdown
$$
\begin{aligned}
(a + b)^2 &= (a + b)(a + b) \\
          &= a^2 + 2ab + b^2
\end{aligned}
$$

$$
|x| = \begin{cases}
  x & \text{si } x \geq 0 \\
  -x & \text{sinon}
\end{cases}
\qquad
M = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}
$$
```

<img src="images/formula-lines-fr.png" alt="Un calcul aligné, une définition par cas et une matrice" width="680">

### Écrire un prix

Deux dollars dans un même paragraphe ouvrent et ferment une formule. Pour un vrai dollar,
on écrit `\$` : `entre 5 \$ et 6 \$`.

## Images

L'image est d'abord **jointe au texte**, là où le site le propose ; on la cite ensuite par
son nom. Une image d'un autre site ne s'affiche pas.

```markdown
![Une masse au bout d'un fil](pendule.svg#25,centre)
```

<img src="images/image-fr.png" alt="Un dessin centré, au quart de la largeur" width="680">

Les mots entre crochets **décrivent l'image** : ils sont lus à voix haute par les lecteurs
d'écran, et la remplacent si elle manque.

Après le nom, un `#`, puis les réglages séparés par des virgules, sans espace :

| Réglage | Effet |
| --- | --- |
| `25`, `50`, `75` | une part de la largeur, en pour cent |
| `pleine` | toute la largeur |
| `centre` | au centre |
| `gauche`, `droite` | sur le côté, et le texte passe à côté |

Sans réglage, l'image garde sa taille, réduite si elle dépasse la page. Sur un téléphone,
`25` et `50` prennent toute la largeur, et rien ne passe à côté de l'image.

### Un texte à côté de l'image

```markdown
![Une masse au bout d'un fil](pendule.svg#25,droite)
Le pendule est lâché sans vitesse. Il oscille autour de la verticale, et ses oscillations
diminuent peu à peu à cause des frottements de l'air. On mesure sa période en comptant dix
allers et retours, puis en divisant la durée par dix : l'erreur commise en déclenchant le
chronomètre est ainsi dix fois plus petite.
```

<img src="images/image-right-fr.png" alt="Un paragraphe qui passe à gauche d'un dessin" width="680">

### Une légende

Entre guillemets, après le nom et ses réglages. Elle s'affiche telle quelle : ni gras, ni
formule.

```markdown
![Une masse au bout d'un fil](pendule.svg#25,centre "Figure 1 : le pendule")
```

<img src="images/image-caption-fr.png" alt="Un dessin centré, sa légende au-dessous" width="680">

Un nom qui contient des espaces se met entre chevrons :
`![Le montage](<mon montage.png>)`. Mieux vaut l'éviter en nommant le fichier.

## Fichiers à télécharger

Un fichier joint au texte se cite entre doubles crochets, après `pj:`. Une barre ajoute les
mots du lien ; sans elle, c'est le nom du fichier.

```markdown
Télécharger [[pj:mesures.zip]] ou [[pj:mesures.zip|le tableau des mesures]].
```

<img src="images/files-fr.png" alt="Deux liens vers un fichier, par son nom puis par des mots" width="680">

- Le nom est **exactement** celui du fichier, avec son extension.
- Un nom que le site ne connaît pas s'affiche en italique, sans lien.
- `#page=3` après le nom d'un PDF l'ouvre à cette page :
  `[[pj:cours.pdf#page=3|la page 3 du cours]]`.
- Les mots du lien ne prennent ni gras ni couleur ; on les met autour :
  `**[[pj:mesures.zip|les mesures]]**`.

## PDF dans la page

`[[pdf:…]]`, **seul dans son paragraphe**, montre le document au milieu du texte :

```text
[[pdf:cours.pdf]]

[[pdf:cours.pdf#page=3|Le cours, à partir de la page 3]]
```

- `#page=3` l'ouvre à cette page.
- Après la barre vient son titre.
- Dans une phrase, ou là où le site ne sait pas montrer un PDF, c'est un lien.

## Vidéos

Une vidéo de YouTube ou de Vimeo se montre au milieu du texte avec `[[video:…]]`, **seul dans
son paragraphe**. L'adresse est celle de sa page, copiée du navigateur ; après la barre vient
la légende.

```markdown
[[video:https://www.youtube.com/watch?v=abcdefghijk#t=1m30|La démonstration]]
```

<img src="images/video-fr.png" alt="Un cadre vide avec un bouton pour lire la vidéo, et sa légende au-dessous" width="680">

- `#t=1m30` fait partir la vidéo de là ; `#t=90` et `#t=1h2m3s` conviennent aussi.
- La vidéo ne se charge qu'**au clic**. Avant, rien n'est demandé à YouTube ni à Vimeo.
- Dans une phrase, la balise donne un lien vers la vidéo. Un lien ordinaire,
  `[texte](https://…)`, reste un lien, même seul dans son paragraphe.
- Les vidéos des autres sites ne se montrent pas : on y mène par un lien.

## Notes de bas de page

`[^1]` dans la phrase appelle une note. La note elle-même s'écrit sur une ligne à part, qui
commence par `[^1]:`, n'importe où dans le texte : juste sous le paragraphe, ou tout à la
fin.

```markdown
La Terre est à 150 millions de kilomètres du Soleil[^distance], et la lumière met huit
minutes à les parcourir[^1].

[^distance]: En **moyenne** : son orbite n'est pas un cercle.

[^1]: On divise la distance par $c$. Voir [la définition du mètre](/metre/).
```

<img src="images/notes-fr.png" alt="Deux appels de note, et les deux notes à la fin du texte" width="680">

- Les notes s'affichent **à la fin du texte**, numérotées dans l'ordre des appels, quel que
  soit leur nom. Un clic sur l'appel mène à la note, et la flèche ramène à l'appel.
- Le nom est un nombre ou un mot, sans espace. Il ne s'affiche pas.
- Une note accepte du gras, un lien, une formule, un fichier. Pour un second paragraphe,
  une ligne vide, puis quatre espaces en début de ligne.
- La même note peut être appelée plusieurs fois : elle a alors autant de flèches.
- Une ligne vide sépare la note du paragraphe suivant ; sinon, il en fait partie.

## Code

Dans une phrase, entre accents graves : `` `x = 1` ``. Sur plusieurs lignes, entre deux
lignes de trois accents graves. Le nom du langage après les premiers met le code en couleur.

````markdown
La fonction `moyenne` :

```python
def moyenne(valeurs):
    """La moyenne d'une liste de nombres."""
    return sum(valeurs) / len(valeurs)
```
````

<img src="images/code-fr.png" alt="Une fonction Python en couleur" width="680">

- Quelques noms de langages : `python`, `c`, `java`, `javascript`, `sql`, `html`, `latex`,
  `bash`. Un nom inconnu laisse le code sans couleur.
- Rien n'agit dans du code : ni étoile, ni dollar, ni crochet.
- Un code qui contient lui-même un accent grave s'entoure de deux :
  ``` `` a`b `` ```.
- Quatre espaces en début de ligne, après une ligne vide, font aussi un bloc de code,
  souvent sans qu'on le veuille.

## Écrire un signe tel quel

Une barre oblique inversée devant un signe l'empêche d'agir.

```markdown
2 \* 3 \* 4, un prix de 5 \$, un \[crochet\], une barre \\.

\# Cette ligne n'est pas un titre.

\- Celle-ci n'est pas une liste.
```

<img src="images/signs-fr.png" alt="Des signes affichés tels quels" width="680">

## Un exemple complet

```markdown
## Mesurer la période d'un pendule

On cherche la période $T$ d'un pendule de longueur $\ell$. Pour de petites oscillations,

$$T = 2\pi \sqrt{\frac{\ell}{g}}$$ (1)

![Une masse au bout d'un fil](pendule.svg#25,droite "Le pendule")
Pour la mesurer, on accroche une masse à un fil fin, et on relève la longueur entre le
point d'attache et le centre de la masse.

1. Écarter la masse d'un **petit angle**, puis la lâcher.
2. Chronométrer dix allers et retours.
3. Recommencer avec une autre longueur.

::: memelargeur
| Longueur (m) | Durée de dix périodes, au chronomètre (s) |
| --- | --- |
| 0,50 | 14,2 |
| 1,00 | 20,1 |
:::

::: attention
La formule (1) ne vaut que pour de **petits** angles.
:::

Le détail est dans [[pj:mesures.zip|le tableau des mesures]].
[À rendre vendredi.]{.rouge}
```

<img src="images/complete-fr.png" alt="Une page complète : titre, image, formule, liste, tableau, encadré et lien" width="680">

## Quand le résultat surprend

| Ce qu'on voit | Pourquoi | Que faire |
| --- | --- | --- |
| Deux lignes se rejoignent | un retour à la ligne seul ne compte pas | une ligne vide, ou `\` en fin de ligne |
| `#Titre` reste tel quel | il manque une espace | `# Titre` |
| Une phrase est devenue un titre | `---` est collé dessous | une ligne vide avant `---` |
| Une liste numérotée reste dans le paragraphe | elle ne commence pas à 1 | une ligne vide avant elle |
| Un sous-élément forme une autre liste | il n'est pas assez décalé | trois espaces sous un numéro |
| Un tableau reste en barres | la ligne de tirets manque, ou n'a pas autant de colonnes que l'en-tête | la compléter |
| Une case est coupée | elle contient une barre | `\|` |
| `[mot]{.rouge}` s'affiche sans couleur | le nom est inconnu, ou ne vaut que pour un bloc | voir [les noms](#tous-les-noms) |
| `{color=#c62828}` s'affiche en toutes lettres | le code n'est pas entre guillemets | `{color="#c62828"}` |
| Tout ce qui suit est dans le cadre | le `:::` de fermeture manque | l'ajouter, seul sur sa ligne |
| Un bloc s'arrête trop tôt | un autre bloc s'est fermé à l'intérieur | `::::` pour celui du dehors |
| Un bout de phrase est devenu une formule | il contient deux dollars | `\$` |
| Une formule s'affiche en rouge | son LaTeX a une erreur | vérifier les accolades et les noms |
| La description remplace l'image | l'image n'est pas jointe, ou son nom diffère | vérifier le nom, l'extension et les majuscules |
| `![…](mon image.png)` reste tel quel | le nom contient une espace | `![…](<mon image.png>)` |
| « Vidéo non reconnue » | l'adresse n'est pas celle d'une vidéo de YouTube ou de Vimeo | la copier depuis la page de la vidéo |
| Une vidéo n'est qu'un lien | la balise n'est pas seule dans son paragraphe | une ligne vide avant et après |
| `[^1]` reste tel quel | aucune ligne `[^1]:` ne donne la note, ou elle porte un autre nom | l'ajouter |
| Une note n'apparaît pas | rien ne l'appelle | mettre `[^1]` dans le texte |
| Un paragraphe s'affiche comme du code | il commence par quatre espaces | les enlever |

## Tous les noms

Chaque nom existe en français et en anglais, et les majuscules ne comptent pas.

| Français | Anglais | Sur des mots | Sur un bloc |
| --- | --- | :---: | :---: |
| `gris` | `gray` | oui | oui |
| `rouge` | `red` | oui | oui |
| `vert` | `green` | oui | oui |
| `bleu` | `blue` | oui | oui |
| `petit` | `small` | oui | oui |
| `grand` | `large` | oui | oui |
| `souligne`, `souligné` | `underline` | oui | oui |
| `surligne`, `surligné` | `mark` | oui | oui |
| `gauche` | `left` | | oui |
| `centre` | `center` | | oui |
| `droite` | `right` | | oui |
| `justifie`, `justifié` | `justify` | | oui |
| `cadre` | `box` | | oui |
| `colonnes` | `columns` | | oui |
| `memelargeur`, `mêmelargeur` | `samewidth` | | oui |
| `nouvellepage` | `newpage` | | oui |
| `info`, `note` | `info`, `note` | | oui |
| `astuce` | `tip` | | oui |
| `attention` | `warning` | | oui |
| `danger` | `danger` | | oui |

Pour les images : `pleine` ou `full`, `centre` ou `center`, `gauche` ou `left`, `droite` ou
`right`.
